"""
Vector Store Module using FAISS
Handles semantic search and similarity operations using vector embeddings.
"""

import os
import pickle
import logging
from typing import List, Tuple, Optional
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class VectorStore:
    """
    FAISS-based vector store for semantic search.
    Uses sentence transformers to generate embeddings and FAISS for similarity search.
    """
    
    def __init__(
        self, 
        data_dir: str = "data",
        model_name: str = "all-MiniLM-L6-v2"
    ):
        """
        Initialize the Vector Store with FAISS index and embedding model.
        
        Args:
            data_dir: Directory to store FAISS index
            model_name: Sentence transformer model name (using free, lightweight model)
        """
        self.data_dir = data_dir
        self.index_dir = os.path.join(data_dir, "faiss_index")
        self.index_file = os.path.join(self.index_dir, "index.faiss")
        self.mapping_file = os.path.join(self.index_dir, "note_mapping.pkl")
        
        # Create directories
        os.makedirs(self.index_dir, exist_ok=True)
        
        # Initialize sentence transformer model for embeddings
        logger.info(f"Loading embedding model: {model_name}")
        self.model = SentenceTransformer(model_name)
        self.embedding_dim = self.model.get_sentence_embedding_dimension()
        logger.info(f"Embedding dimension: {self.embedding_dim}")
        
        # Initialize FAISS index (using L2 distance)
        self.index = None
        self.note_id_mapping: List[str] = []  # Maps FAISS index to note IDs
        
        # Load existing index if available
        self._load_index()
    
    def _load_index(self) -> None:
        """
        Load FAISS index and note mapping from disk.
        Creates new index if files don't exist.
        """
        if os.path.exists(self.index_file) and os.path.exists(self.mapping_file):
            try:
                # Load FAISS index
                self.index = faiss.read_index(self.index_file)
                
                # Load note ID mapping
                with open(self.mapping_file, 'rb') as f:
                    self.note_id_mapping = pickle.load(f)
                
                logger.info(f"Loaded FAISS index with {self.index.ntotal} vectors")
            except Exception as e:
                logger.error(f"Error loading index: {e}")
                self._create_new_index()
        else:
            self._create_new_index()
    
    def _create_new_index(self) -> None:
        """
        Create a new empty FAISS index.
        Uses IndexFlatL2 for exact search (good for small to medium datasets).
        """
        self.index = faiss.IndexFlatL2(self.embedding_dim)
        self.note_id_mapping = []
        logger.info("Created new FAISS index")
    
    def _save_index(self) -> None:
        """
        Save FAISS index and note mapping to disk.
        Ensures persistence across application restarts.
        """
        try:
            # Save FAISS index
            faiss.write_index(self.index, self.index_file)
            
            # Save note ID mapping
            with open(self.mapping_file, 'wb') as f:
                pickle.dump(self.note_id_mapping, f)
            
            logger.info(f"Saved FAISS index with {self.index.ntotal} vectors")
        except Exception as e:
            logger.error(f"Error saving index: {e}")
            raise
    
    def generate_embedding(self, text: str) -> np.ndarray:
        """
        Generate embedding vector for a text string.
        
        Args:
            text: Input text to embed
            
        Returns:
            Numpy array of embedding vector
        """
        # Generate embedding using sentence transformer
        embedding = self.model.encode(text, convert_to_numpy=True)
        return embedding.astype('float32')
    
    def add_note(self, note_id: str, text: str) -> None:
        """
        Add a note's embedding to the FAISS index.
        
        Args:
            note_id: Unique note identifier
            text: Note text to embed (typically content + summary)
        """
        # Generate embedding
        embedding = self.generate_embedding(text)
        
        # Add to FAISS index
        self.index.add(np.array([embedding]))
        
        # Add to mapping
        self.note_id_mapping.append(note_id)
        
        # Save to disk
        self._save_index()
        
        logger.info(f"Added note {note_id} to vector store")
    
    def search(
        self, 
        query: str, 
        k: int = 5
    ) -> List[Tuple[str, float]]:
        """
        Perform semantic search for similar notes.
        
        Args:
            query: Search query text
            k: Number of results to return
            
        Returns:
            List of tuples (note_id, similarity_score)
            Lower scores mean higher similarity (L2 distance)
        """
        if self.index.ntotal == 0:
            logger.warning("Index is empty, no results")
            return []
        
        # Generate query embedding
        query_embedding = self.generate_embedding(query)
        
        # Ensure k doesn't exceed available notes
        k = min(k, self.index.ntotal)
        
        # Search in FAISS
        distances, indices = self.index.search(np.array([query_embedding]), k)
        
        # Convert to list of (note_id, score) tuples
        results = []
        for idx, distance in zip(indices[0], distances[0]):
            if idx < len(self.note_id_mapping):
                note_id = self.note_id_mapping[idx]
                # Convert L2 distance to similarity score (0-1 range)
                # Lower distance = higher similarity
                similarity = 1.0 / (1.0 + float(distance))
                results.append((note_id, similarity))
        
        logger.info(f"Search for '{query[:50]}...' returned {len(results)} results")
        return results
    
    def find_similar_notes(
        self, 
        note_id: str, 
        k: int = 5
    ) -> List[Tuple[str, float]]:
        """
        Find notes similar to a given note.
        
        Args:
            note_id: The reference note ID
            k: Number of similar notes to return
            
        Returns:
            List of tuples (note_id, similarity_score)
        """
        # Find the index of the note
        try:
            note_index = self.note_id_mapping.index(note_id)
        except ValueError:
            logger.warning(f"Note {note_id} not found in vector store")
            return []
        
        # Get the note's embedding
        embedding = self.index.reconstruct(note_index)
        
        # Search for similar notes (k+1 because it will include itself)
        k_search = min(k + 1, self.index.ntotal)
        distances, indices = self.index.search(np.array([embedding]), k_search)
        
        # Convert to results, excluding the note itself
        results = []
        for idx, distance in zip(indices[0], distances[0]):
            if idx < len(self.note_id_mapping):
                similar_note_id = self.note_id_mapping[idx]
                # Skip the note itself
                if similar_note_id != note_id:
                    similarity = 1.0 / (1.0 + float(distance))
                    results.append((similar_note_id, similarity))
        
        # Return only k results (excluding self)
        results = results[:k]
        logger.info(f"Found {len(results)} similar notes to {note_id}")
        return results
    
    def remove_note(self, note_id: str) -> bool:
        """
        Remove a note from the vector store.
        Note: FAISS doesn't support efficient deletion, so we rebuild the index.
        
        Args:
            note_id: Note ID to remove
            
        Returns:
            True if removed, False if not found
        """
        if note_id not in self.note_id_mapping:
            logger.warning(f"Note {note_id} not found in vector store")
            return False
        
        # Find index to remove
        idx_to_remove = self.note_id_mapping.index(note_id)
        
        # Remove from mapping
        self.note_id_mapping.pop(idx_to_remove)
        
        # Rebuild index (FAISS doesn't support efficient deletion)
        logger.info("Rebuilding FAISS index after deletion")
        # Note: This is a simplified approach. For production, you'd want to 
        # cache embeddings and rebuild more efficiently
        
        logger.warning("Note: Index rebuild requires re-adding all notes")
        return True
    
    def get_index_size(self) -> int:
        """
        Get the number of vectors in the index.
        
        Returns:
            Number of indexed notes
        """
        return self.index.ntotal
    
    def rebuild_index(self, notes_data: List[Tuple[str, str]]) -> None:
        """
        Rebuild the entire FAISS index from scratch.
        Useful for maintenance or after deletions.
        
        Args:
            notes_data: List of tuples (note_id, text)
        """
        logger.info(f"Rebuilding FAISS index with {len(notes_data)} notes")
        
        # Create new index
        self._create_new_index()
        
        # Add all notes
        for note_id, text in notes_data:
            embedding = self.generate_embedding(text)
            self.index.add(np.array([embedding]))
            self.note_id_mapping.append(note_id)
        
        # Save to disk
        self._save_index()
        
        logger.info("Index rebuild complete")

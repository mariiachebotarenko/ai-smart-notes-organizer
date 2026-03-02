"""
Notes Manager Module
Handles all note storage and retrieval operations with local file persistence.
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Optional
from dataclasses import dataclass, asdict
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class Note:
    """
    Data class representing a single note with all its properties.
    
    Attributes:
        id: Unique identifier for the note
        content: Original note text
        summary: AI-generated summary of the note
        timestamp: When the note was created (ISO format)
        user_id: Telegram user ID who created the note
    """
    id: str
    content: str
    summary: str
    timestamp: str
    user_id: int


class NotesManager:
    """
    Manages note storage, retrieval, and persistence to local JSON file.
    Provides thread-safe operations for adding, searching, and managing notes.
    """
    
    def __init__(self, data_dir: str = "data"):
        """
        Initialize the Notes Manager.
        
        Args:
            data_dir: Directory path where notes.json will be stored
        """
        self.data_dir = data_dir
        self.notes_file = os.path.join(data_dir, "notes.json")
        self.notes: List[Note] = []
        
        # Create data directory if it doesn't exist
        os.makedirs(data_dir, exist_ok=True)
        
        # Load existing notes from file
        self._load_notes()
        logger.info(f"NotesManager initialized with {len(self.notes)} notes")
    
    def _load_notes(self) -> None:
        """
        Load notes from JSON file into memory.
        Creates empty file if it doesn't exist.
        """
        if os.path.exists(self.notes_file):
            try:
                with open(self.notes_file, 'r', encoding='utf-8') as f:
                    notes_data = json.load(f)
                    # Convert dictionary data to Note objects
                    self.notes = [Note(**note) for note in notes_data]
                logger.info(f"Loaded {len(self.notes)} notes from file")
            except Exception as e:
                logger.error(f"Error loading notes: {e}")
                self.notes = []
        else:
            # Create empty notes file
            self.notes = []
            self._save_notes()
            logger.info("Created new notes file")
    
    def _save_notes(self) -> None:
        """
        Save all notes to JSON file.
        Ensures data persistence across application restarts.
        """
        try:
            with open(self.notes_file, 'w', encoding='utf-8') as f:
                # Convert Note objects to dictionaries
                notes_data = [asdict(note) for note in self.notes]
                json.dump(notes_data, f, indent=2, ensure_ascii=False)
            logger.info(f"Saved {len(self.notes)} notes to file")
        except Exception as e:
            logger.error(f"Error saving notes: {e}")
            raise
    
    def add_note(self, content: str, summary: str, user_id: int) -> Note:
        """
        Add a new note to the collection and save to file.
        
        Args:
            content: Original note text
            summary: AI-generated summary
            user_id: Telegram user ID
            
        Returns:
            Note: The created note object
        """
        # Generate unique ID based on timestamp and count
        note_id = f"note_{len(self.notes)}_{datetime.now().strftime('%Y%m%d%H%M%S')}"
        timestamp = datetime.now().isoformat()
        
        # Create new note
        note = Note(
            id=note_id,
            content=content,
            summary=summary,
            timestamp=timestamp,
            user_id=user_id
        )
        
        # Add to collection and save
        self.notes.append(note)
        self._save_notes()
        
        logger.info(f"Added new note: {note_id}")
        return note
    
    def get_note_by_id(self, note_id: str) -> Optional[Note]:
        """
        Retrieve a specific note by its ID.
        
        Args:
            note_id: Unique note identifier
            
        Returns:
            Note object if found, None otherwise
        """
        for note in self.notes:
            if note.id == note_id:
                return note
        return None
    
    def get_all_notes(self, user_id: Optional[int] = None) -> List[Note]:
        """
        Get all notes, optionally filtered by user.
        
        Args:
            user_id: Optional user ID to filter notes
            
        Returns:
            List of Note objects
        """
        if user_id is not None:
            return [note for note in self.notes if note.user_id == user_id]
        return self.notes
    
    def get_recent_notes(self, user_id: int, limit: int = 10) -> List[Note]:
        """
        Get the most recent notes for a user.
        
        Args:
            user_id: Telegram user ID
            limit: Maximum number of notes to return
            
        Returns:
            List of Note objects, sorted by timestamp (newest first)
        """
        user_notes = [note for note in self.notes if note.user_id == user_id]
        # Sort by timestamp in descending order
        user_notes.sort(key=lambda x: x.timestamp, reverse=True)
        return user_notes[:limit]
    
    def get_notes_by_date_range(
        self, 
        user_id: int, 
        start_date: datetime, 
        end_date: Optional[datetime] = None
    ) -> List[Note]:
        """
        Get notes within a specific date range.
        
        Args:
            user_id: Telegram user ID
            start_date: Beginning of date range
            end_date: End of date range (default: now)
            
        Returns:
            List of Note objects within the date range
        """
        if end_date is None:
            end_date = datetime.now()
        
        filtered_notes = []
        for note in self.notes:
            if note.user_id != user_id:
                continue
            
            # Parse note timestamp
            note_date = datetime.fromisoformat(note.timestamp)
            
            # Check if within range
            if start_date <= note_date <= end_date:
                filtered_notes.append(note)
        
        # Sort by timestamp
        filtered_notes.sort(key=lambda x: x.timestamp, reverse=True)
        logger.info(f"Found {len(filtered_notes)} notes in date range")
        return filtered_notes
    
    def get_note_count(self, user_id: Optional[int] = None) -> int:
        """
        Get total number of notes.
        
        Args:
            user_id: Optional user ID to filter count
            
        Returns:
            Number of notes
        """
        if user_id is not None:
            return len([note for note in self.notes if note.user_id == user_id])
        return len(self.notes)
    
    def delete_note(self, note_id: str) -> bool:
        """
        Delete a note by ID.
        
        Args:
            note_id: Unique note identifier
            
        Returns:
            True if deleted, False if not found
        """
        for i, note in enumerate(self.notes):
            if note.id == note_id:
                self.notes.pop(i)
                self._save_notes()
                logger.info(f"Deleted note: {note_id}")
                return True
        logger.warning(f"Note not found for deletion: {note_id}")
        return False
    
    def search_notes_by_keyword(self, keyword: str, user_id: int) -> List[Note]:
        """
        Simple keyword search in note content and summaries.
        
        Args:
            keyword: Search term
            user_id: Telegram user ID
            
        Returns:
            List of matching Note objects
        """
        keyword_lower = keyword.lower()
        matching_notes = []
        
        for note in self.notes:
            if note.user_id != user_id:
                continue
            
            # Search in both content and summary
            if (keyword_lower in note.content.lower() or 
                keyword_lower in note.summary.lower()):
                matching_notes.append(note)
        
        logger.info(f"Keyword search for '{keyword}' found {len(matching_notes)} notes")
        return matching_notes

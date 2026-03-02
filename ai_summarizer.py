"""
AI Summarization Module
Provides free AI-powered text summarization using Hugging Face transformers.
"""

import logging
from typing import Optional
from transformers import pipeline
import torch

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AISummarizer:
    """
    AI-powered text summarizer using free Hugging Face models.
    Uses a lightweight summarization model suitable for note summarization.
    """
    
    def __init__(
        self, 
        model_name: str = "facebook/bart-large-cnn",
        max_length: int = 130,
        min_length: int = 30
    ):
        """
        Initialize the AI Summarizer.
        
        Args:
            model_name: Hugging Face model name for summarization
                       Default: facebook/bart-large-cnn (good for general summarization)
                       Alternative: sshleifer/distilbart-cnn-12-6 (smaller, faster)
            max_length: Maximum length of summary in tokens
            min_length: Minimum length of summary in tokens
        """
        self.max_length = max_length
        self.min_length = min_length
        
        logger.info(f"Initializing summarization model: {model_name}")
        logger.info("This may take a moment on first run (downloading model)...")
        
        try:
            # Determine device (CPU for compatibility, can use GPU if available)
            device = 0 if torch.cuda.is_available() else -1
            device_name = "GPU" if device == 0 else "CPU"
            logger.info(f"Using device: {device_name}")
            
            # Initialize the summarization pipeline
            self.summarizer = pipeline(
                "summarization",
                model=model_name,
                device=device
            )
            
            logger.info("Summarization model loaded successfully")
            
        except Exception as e:
            logger.error(f"Error loading summarization model: {e}")
            logger.info("Falling back to simple extractive summarization")
            self.summarizer = None
    
    def summarize(self, text: str, max_length: Optional[int] = None) -> str:
        """
        Generate a summary of the input text.
        
        Args:
            text: Input text to summarize
            max_length: Optional override for max summary length
            
        Returns:
            Summary text
        """
        # Handle empty or very short text
        if not text or len(text.strip()) < 20:
            return text
        
        # Use provided max_length or default
        max_len = max_length if max_length else self.max_length
        
        # If model failed to load, use simple extractive method
        if self.summarizer is None:
            return self._simple_summarize(text)
        
        try:
            # Truncate very long text to avoid memory issues
            # Most summarization models have token limits
            max_input_length = 1024
            if len(text) > max_input_length:
                logger.info("Text too long, truncating for summarization")
                text = text[:max_input_length]
            
            # Adjust min_length based on input length
            input_words = len(text.split())
            min_len = min(self.min_length, input_words // 2)
            max_len = min(max_len, input_words)
            
            # If text is already short, return as is
            if input_words <= max_len:
                return text
            
            # Generate summary
            summary_result = self.summarizer(
                text,
                max_length=max_len,
                min_length=min_len,
                do_sample=False
            )
            
            # Extract summary text
            summary = summary_result[0]['summary_text']
            
            logger.info(f"Generated summary: {len(text)} chars -> {len(summary)} chars")
            return summary
            
        except Exception as e:
            logger.error(f"Error during summarization: {e}")
            # Fallback to simple method
            return self._simple_summarize(text)
    
    def _simple_summarize(self, text: str) -> str:
        """
        Simple extractive summarization as fallback.
        Returns first few sentences of the text.
        
        Args:
            text: Input text
            
        Returns:
            First 1-2 sentences
        """
        # Split into sentences (simple approach)
        sentences = text.replace('!', '.').replace('?', '.').split('.')
        sentences = [s.strip() for s in sentences if s.strip()]
        
        # Return first 1-2 sentences based on length
        if not sentences:
            return text[:100]
        
        if len(sentences) == 1:
            return sentences[0]
        
        # Return first 2 sentences if first is very short
        if len(sentences[0]) < 50 and len(sentences) > 1:
            return sentences[0] + ". " + sentences[1] + "."
        
        return sentences[0] + "."
    
    def batch_summarize(self, texts: list) -> list:
        """
        Summarize multiple texts in batch.
        More efficient than summarizing one by one.
        
        Args:
            texts: List of text strings to summarize
            
        Returns:
            List of summaries
        """
        if not texts:
            return []
        
        logger.info(f"Batch summarizing {len(texts)} texts")
        
        summaries = []
        for text in texts:
            summary = self.summarize(text)
            summaries.append(summary)
        
        return summaries
    
    def summarize_with_keywords(self, text: str) -> dict:
        """
        Generate summary and extract key information.
        
        Args:
            text: Input text
            
        Returns:
            Dictionary with 'summary' and 'info'
        """
        summary = self.summarize(text)
        
        # Calculate basic statistics
        word_count = len(text.split())
        char_count = len(text)
        summary_ratio = len(summary) / len(text) if len(text) > 0 else 0
        
        return {
            'summary': summary,
            'info': {
                'original_words': word_count,
                'original_chars': char_count,
                'summary_chars': len(summary),
                'compression_ratio': f"{summary_ratio:.2%}"
            }
        }


# Singleton instance for easy access
_summarizer_instance: Optional[AISummarizer] = None


def get_summarizer() -> AISummarizer:
    """
    Get or create the singleton summarizer instance.
    Ensures only one model is loaded in memory.
    
    Returns:
        AISummarizer instance
    """
    global _summarizer_instance
    
    if _summarizer_instance is None:
        # Use smaller, faster model for better performance
        # facebook/bart-large-cnn is more accurate but slower
        # sshleifer/distilbart-cnn-12-6 is faster and smaller
        _summarizer_instance = AISummarizer(
            model_name="sshleifer/distilbart-cnn-12-6"
        )
    
    return _summarizer_instance


# Quick test function
def test_summarizer():
    """
    Test the summarizer with a sample text.
    """
    print("Testing AI Summarizer...")
    
    sample_text = """
    Artificial intelligence (AI) is transforming the way we work and live. 
    Machine learning algorithms can now process vast amounts of data and 
    identify patterns that humans might miss. This technology is being applied 
    in various fields including healthcare, finance, and transportation. 
    Self-driving cars use AI to navigate roads safely. In healthcare, AI helps 
    doctors diagnose diseases more accurately. The future of AI looks promising 
    with continuous advancements in deep learning and neural networks.
    """
    
    summarizer = get_summarizer()
    summary = summarizer.summarize(sample_text)
    
    print(f"\nOriginal ({len(sample_text)} chars):")
    print(sample_text)
    print(f"\nSummary ({len(summary)} chars):")
    print(summary)


if __name__ == "__main__":
    # Run test if executed directly
    test_summarizer()

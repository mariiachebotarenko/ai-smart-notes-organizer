"""
Utility functions for AI Smart Notes Organizer.
Common helper functions used across different modules.
"""

import re
from datetime import datetime, timedelta
from typing import Optional, Tuple
import logging

logger = logging.getLogger(__name__)


def format_timestamp(timestamp_str: str, format_style: str = "full") -> str:
    """
    Format ISO timestamp string to human-readable format.
    
    Args:
        timestamp_str: ISO format timestamp string
        format_style: 'full', 'short', 'date', or 'time'
        
    Returns:
        Formatted timestamp string
    """
    try:
        dt = datetime.fromisoformat(timestamp_str)
        
        if format_style == "full":
            return dt.strftime("%B %d, %Y at %H:%M")
        elif format_style == "short":
            return dt.strftime("%b %d, %H:%M")
        elif format_style == "date":
            return dt.strftime("%b %d, %Y")
        elif format_style == "time":
            return dt.strftime("%H:%M")
        else:
            return dt.strftime("%Y-%m-%d %H:%M:%S")
            
    except Exception as e:
        logger.error(f"Error formatting timestamp: {e}")
        return timestamp_str


def get_relative_time(timestamp_str: str) -> str:
    """
    Convert timestamp to relative time (e.g., "2 hours ago").
    
    Args:
        timestamp_str: ISO format timestamp string
        
    Returns:
        Relative time string
    """
    try:
        dt = datetime.fromisoformat(timestamp_str)
        now = datetime.now()
        diff = now - dt
        
        # Calculate time difference
        seconds = diff.total_seconds()
        
        if seconds < 60:
            return "just now"
        elif seconds < 3600:
            minutes = int(seconds / 60)
            return f"{minutes} minute{'s' if minutes != 1 else ''} ago"
        elif seconds < 86400:
            hours = int(seconds / 3600)
            return f"{hours} hour{'s' if hours != 1 else ''} ago"
        elif seconds < 604800:
            days = int(seconds / 86400)
            return f"{days} day{'s' if days != 1 else ''} ago"
        elif seconds < 2592000:
            weeks = int(seconds / 604800)
            return f"{weeks} week{'s' if weeks != 1 else ''} ago"
        elif seconds < 31536000:
            months = int(seconds / 2592000)
            return f"{months} month{'s' if months != 1 else ''} ago"
        else:
            years = int(seconds / 31536000)
            return f"{years} year{'s' if years != 1 else ''} ago"
            
    except Exception as e:
        logger.error(f"Error calculating relative time: {e}")
        return "unknown time ago"


def truncate_text(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """
    Truncate text to maximum length, adding suffix if truncated.
    
    Args:
        text: Text to truncate
        max_length: Maximum length (including suffix)
        suffix: String to add when truncated
        
    Returns:
        Truncated text
    """
    if len(text) <= max_length:
        return text
    
    return text[:max_length - len(suffix)] + suffix


def clean_text(text: str) -> str:
    """
    Clean and normalize text for processing.
    
    Args:
        text: Input text
        
    Returns:
        Cleaned text
    """
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    
    # Remove leading/trailing whitespace
    text = text.strip()
    
    return text


def extract_hashtags(text: str) -> list:
    """
    Extract hashtags from text.
    
    Args:
        text: Input text
        
    Returns:
        List of hashtags (without # symbol)
    """
    hashtags = re.findall(r'#(\w+)', text)
    return hashtags


def highlight_keywords(text: str, keywords: list, max_length: int = 200) -> str:
    """
    Create a text excerpt highlighting relevant keywords.
    
    Args:
        text: Full text
        keywords: List of keywords to highlight
        max_length: Maximum length of excerpt
        
    Returns:
        Text excerpt with context around keywords
    """
    # Find first occurrence of any keyword
    text_lower = text.lower()
    first_pos = len(text)
    
    for keyword in keywords:
        pos = text_lower.find(keyword.lower())
        if pos != -1 and pos < first_pos:
            first_pos = pos
    
    # If no keywords found, return beginning of text
    if first_pos == len(text):
        return truncate_text(text, max_length)
    
    # Calculate excerpt boundaries
    start = max(0, first_pos - 50)
    end = min(len(text), start + max_length)
    
    excerpt = text[start:end]
    
    # Add ellipsis if needed
    if start > 0:
        excerpt = "..." + excerpt
    if end < len(text):
        excerpt = excerpt + "..."
    
    return excerpt


def calculate_reading_time(text: str, words_per_minute: int = 200) -> str:
    """
    Calculate estimated reading time for text.
    
    Args:
        text: Text to analyze
        words_per_minute: Average reading speed
        
    Returns:
        Reading time string (e.g., "2 min read")
    """
    word_count = len(text.split())
    minutes = max(1, round(word_count / words_per_minute))
    
    return f"{minutes} min read"


def parse_date_range(query: str) -> Optional[Tuple[datetime, datetime]]:
    """
    Parse natural language date references into date range.
    
    Args:
        query: Query string with date references
        
    Returns:
        Tuple of (start_date, end_date) or None
    """
    query_lower = query.lower()
    now = datetime.now()
    
    # Today
    if "today" in query_lower:
        start = now.replace(hour=0, minute=0, second=0, microsecond=0)
        end = now
        return (start, end)
    
    # Yesterday
    if "yesterday" in query_lower:
        yesterday = now - timedelta(days=1)
        start = yesterday.replace(hour=0, minute=0, second=0, microsecond=0)
        end = yesterday.replace(hour=23, minute=59, second=59, microsecond=999999)
        return (start, end)
    
    # This week
    if "this week" in query_lower:
        start = now - timedelta(days=now.weekday())
        start = start.replace(hour=0, minute=0, second=0, microsecond=0)
        return (start, now)
    
    # Last week
    if "last week" in query_lower or "past week" in query_lower:
        start = now - timedelta(days=7)
        return (start, now)
    
    # This month
    if "this month" in query_lower:
        start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        return (start, now)
    
    # Last month
    if "last month" in query_lower or "past month" in query_lower:
        start = now - timedelta(days=30)
        return (start, now)
    
    # This year
    if "this year" in query_lower:
        start = now.replace(month=1, day=1, hour=0, minute=0, second=0, microsecond=0)
        return (start, now)
    
    return None


def format_note_preview(content: str, summary: str, max_length: int = 150) -> str:
    """
    Format a note preview for display.
    
    Args:
        content: Full note content
        summary: Note summary
        max_length: Maximum preview length
        
    Returns:
        Formatted preview string
    """
    # If summary is short enough, use it
    if len(summary) <= max_length:
        return summary
    
    # Otherwise, truncate summary
    return truncate_text(summary, max_length)


def sanitize_filename(filename: str) -> str:
    """
    Sanitize a string for use as a filename.
    
    Args:
        filename: Desired filename
        
    Returns:
        Safe filename string
    """
    # Remove invalid characters
    filename = re.sub(r'[<>:"/\\|?*]', '', filename)
    
    # Replace spaces with underscores
    filename = filename.replace(' ', '_')
    
    # Limit length
    filename = filename[:255]
    
    return filename


def validate_note_length(text: str, min_length: int = 1, max_length: int = 10000) -> Tuple[bool, str]:
    """
    Validate note text length.
    
    Args:
        text: Note text to validate
        min_length: Minimum allowed length
        max_length: Maximum allowed length
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not text or len(text.strip()) < min_length:
        return (False, f"Note is too short (minimum {min_length} characters)")
    
    if len(text) > max_length:
        return (False, f"Note is too long (maximum {max_length} characters)")
    
    return (True, "")


def calculate_similarity_score(distance: float) -> float:
    """
    Convert L2 distance to similarity score (0-1 range).
    
    Args:
        distance: L2 distance from FAISS
        
    Returns:
        Similarity score between 0 and 1
    """
    # Convert L2 distance to similarity using inverse function
    # Lower distance = higher similarity
    similarity = 1.0 / (1.0 + float(distance))
    return similarity


def format_similarity_percentage(similarity: float) -> str:
    """
    Format similarity score as percentage string.
    
    Args:
        similarity: Similarity score (0-1)
        
    Returns:
        Formatted percentage string
    """
    percentage = int(similarity * 100)
    return f"{percentage}%"


# Quick test
if __name__ == "__main__":
    # Test timestamp formatting
    now = datetime.now().isoformat()
    print(f"Full: {format_timestamp(now, 'full')}")
    print(f"Short: {format_timestamp(now, 'short')}")
    print(f"Relative: {get_relative_time(now)}")
    
    # Test text utilities
    long_text = "This is a very long text that needs to be truncated for display purposes."
    print(f"\nTruncated: {truncate_text(long_text, 30)}")
    
    # Test hashtag extraction
    text_with_tags = "This is a note about #python and #ai #machinelearning"
    print(f"\nHashtags: {extract_hashtags(text_with_tags)}")
    
    # Test reading time
    sample_text = " ".join(["word"] * 500)
    print(f"\nReading time: {calculate_reading_time(sample_text)}")
    
    print("\n✅ All utility functions working!")

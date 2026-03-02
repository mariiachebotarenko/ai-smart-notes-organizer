"""
AI Smart Notes Organizer
An intelligent note management system with AI-powered summarization and semantic search.

Version: 1.0.0
"""

__version__ = "1.0.0"
__author__ = "AI Smart Notes Team"
__description__ = "Telegram bot for intelligent note management with AI"

# Import main components for easy access
from .notes_manager import NotesManager, Note
from .vector_store import VectorStore
from .ai_summarizer import AISummarizer, get_summarizer

__all__ = [
    'NotesManager',
    'Note',
    'VectorStore',
    'AISummarizer',
    'get_summarizer',
]

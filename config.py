"""
Configuration module for AI Smart Notes Organizer.
Centralizes all configuration settings with sensible defaults.
"""

import os
from dataclasses import dataclass
from typing import Optional


@dataclass
class BotConfig:
    """
    Bot configuration settings loaded from environment variables.
    
    Attributes:
        telegram_token: Telegram bot token from BotFather
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR)
        max_search_results: Maximum number of search results to return
        data_dir: Directory for storing data files
        summarization_model: Hugging Face model for summarization
        embedding_model: Sentence transformer model for embeddings
        max_note_length: Maximum characters for a single note
        min_summary_length: Minimum length of AI-generated summaries
        max_summary_length: Maximum length of AI-generated summaries
    """
    telegram_token: str
    log_level: str = "INFO"
    max_search_results: int = 5
    data_dir: str = "data"
    
    # AI Model configurations
    summarization_model: str = "sshleifer/distilbart-cnn-12-6"
    embedding_model: str = "all-MiniLM-L6-v2"
    
    # Note constraints
    max_note_length: int = 10000
    min_summary_length: int = 30
    max_summary_length: int = 130
    
    # Search configurations
    similarity_threshold: float = 0.3
    
    @classmethod
    def from_env(cls) -> 'BotConfig':
        """
        Create configuration from environment variables.
        
        Returns:
            BotConfig instance with settings from environment
            
        Raises:
            ValueError: If required environment variables are missing
        """
        token = os.getenv('TELEGRAM_BOT_TOKEN')
        if not token:
            raise ValueError(
                "TELEGRAM_BOT_TOKEN not found in environment. "
                "Please create a .env file with your bot token."
            )
        
        return cls(
            telegram_token=token,
            log_level=os.getenv('LOG_LEVEL', 'INFO'),
            max_search_results=int(os.getenv('MAX_SEARCH_RESULTS', '5')),
            data_dir=os.getenv('DATA_DIR', 'data'),
            summarization_model=os.getenv(
                'SUMMARIZATION_MODEL', 
                'sshleifer/distilbart-cnn-12-6'
            ),
            embedding_model=os.getenv(
                'EMBEDDING_MODEL',
                'all-MiniLM-L6-v2'
            ),
            max_note_length=int(os.getenv('MAX_NOTE_LENGTH', '10000')),
            min_summary_length=int(os.getenv('MIN_SUMMARY_LENGTH', '30')),
            max_summary_length=int(os.getenv('MAX_SUMMARY_LENGTH', '130')),
            similarity_threshold=float(os.getenv('SIMILARITY_THRESHOLD', '0.3'))
        )
    
    def validate(self) -> bool:
        """
        Validate configuration settings.
        
        Returns:
            True if configuration is valid
            
        Raises:
            ValueError: If configuration is invalid
        """
        if not self.telegram_token:
            raise ValueError("Telegram token is required")
        
        if self.max_search_results < 1:
            raise ValueError("max_search_results must be at least 1")
        
        if self.min_summary_length >= self.max_summary_length:
            raise ValueError(
                "min_summary_length must be less than max_summary_length"
            )
        
        if not (0.0 <= self.similarity_threshold <= 1.0):
            raise ValueError("similarity_threshold must be between 0 and 1")
        
        return True
    
    def __str__(self) -> str:
        """
        String representation of configuration (hides token).
        
        Returns:
            Configuration summary string
        """
        token_preview = self.telegram_token[:10] + "..." if self.telegram_token else "NOT SET"
        return f"""
Bot Configuration:
------------------
Telegram Token: {token_preview}
Log Level: {self.log_level}
Max Search Results: {self.max_search_results}
Data Directory: {self.data_dir}
Summarization Model: {self.summarization_model}
Embedding Model: {self.embedding_model}
Max Note Length: {self.max_note_length}
Summary Length: {self.min_summary_length}-{self.max_summary_length}
Similarity Threshold: {self.similarity_threshold}
        """


# Singleton config instance
_config: Optional[BotConfig] = None


def get_config() -> BotConfig:
    """
    Get the global configuration instance.
    Creates it from environment if not already loaded.
    
    Returns:
        BotConfig instance
    """
    global _config
    
    if _config is None:
        _config = BotConfig.from_env()
        _config.validate()
    
    return _config


def reload_config() -> BotConfig:
    """
    Reload configuration from environment.
    Useful for testing or runtime configuration changes.
    
    Returns:
        New BotConfig instance
    """
    global _config
    _config = BotConfig.from_env()
    _config.validate()
    return _config


if __name__ == "__main__":
    # Test configuration loading
    from dotenv import load_dotenv
    load_dotenv()
    
    config = get_config()
    print(config)

"""
AI Smart Notes Organizer - Telegram Bot
Main bot application that integrates all components for intelligent note management.
"""

import os
import logging
from datetime import datetime, timedelta
from typing import Optional
from dotenv import load_dotenv

# Telegram bot imports
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

# Import our custom modules
from notes_manager import NotesManager
from vector_store import VectorStore
from ai_summarizer import get_summarizer
from dateutil import parser as date_parser
import re

# Load environment variables from .env file
load_dotenv()

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


class SmartNotesBot:
    """
    Main bot class that coordinates all note management operations.
    Handles Telegram interactions and integrates AI, storage, and search components.
    """
    
    def __init__(self):
        """
        Initialize the Smart Notes Bot with all required components.
        """
        logger.info("Initializing AI Smart Notes Organizer Bot...")
        
        # Get configuration from environment
        self.token = os.getenv('TELEGRAM_BOT_TOKEN')
        if not self.token:
            raise ValueError("TELEGRAM_BOT_TOKEN not found in .env file")
        
        self.max_search_results = int(os.getenv('MAX_SEARCH_RESULTS', '5'))
        
        # Initialize core components
        self.notes_manager = NotesManager()
        self.vector_store = VectorStore()
        self.summarizer = get_summarizer()
        
        logger.info("All components initialized successfully")
    
    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Handle /start command - welcome message and bot introduction.
        
        Args:
            update: Telegram update object
            context: Callback context
        """
        user = update.effective_user
        welcome_message = f"""
👋 Hello {user.first_name}! Welcome to **AI Smart Notes Organizer**!

🤖 I'm your intelligent note-taking assistant powered by AI.

**What I can do:**
✅ Save your notes automatically
🧠 Generate smart summaries using AI
🔍 Semantic search (find notes by meaning, not just keywords)
🔗 Discover related notes
📅 Time-based queries (e.g., "What did I write about marketing last month?")

**How to use:**
📝 Just send me any text and I'll save it as a note
💬 Or use these commands:

/note <text> - Save a new note
/search <query> - Search your notes
/recent - Show recent notes
/stats - View your statistics
/help - Show this help message

Try sending me a note now! 📝
        """
        await update.message.reply_text(welcome_message, parse_mode='Markdown')
    
    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Handle /help command - show available commands.
        
        Args:
            update: Telegram update object
            context: Callback context
        """
        help_text = """
📚 **Available Commands:**

*Basic Operations:*
/start - Start the bot
/help - Show this help message

*Note Management:*
/note <text> - Save a new note with summary
📝 Or just send any text directly!

*Search & Discovery:*
/search <query> - Semantic search in your notes
   Example: `/search marketing ideas`
   Example: `/search What did I write about Python last week?`

/recent - Show your 10 most recent notes

*Statistics:*
/stats - View your note-taking statistics

*Tips:*
💡 For time-based searches, include time references:
   - "last week", "last month", "yesterday"
   - "in January", "this year"

💡 Search by meaning, not just keywords!
   - Instead of exact words, describe what you're looking for

💡 Each note is automatically summarized by AI

Have questions? Just send me a message! 🤖
        """
        await update.message.reply_text(help_text, parse_mode='Markdown')
    
    async def note_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Handle /note command - explicitly save a note.
        
        Args:
            update: Telegram update object
            context: Callback context
        """
        # Extract note text from command
        if not context.args:
            await update.message.reply_text(
                "❌ Please provide note text.\nUsage: `/note Your note text here`",
                parse_mode='Markdown'
            )
            return
        
        note_text = ' '.join(context.args)
        await self._save_note(update, note_text)
    
    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Handle regular text messages - treat them as notes.
        
        Args:
            update: Telegram update object
            context: Callback context
        """
        note_text = update.message.text
        await self._save_note(update, note_text)
    
    async def _save_note(self, update: Update, note_text: str):
        """
        Save a note with AI summary and vector embedding.
        
        Args:
            update: Telegram update object
            note_text: The note content to save
        """
        user_id = update.effective_user.id
        
        # Send processing message
        processing_msg = await update.message.reply_text("💭 Processing your note...")
        
        try:
            # Generate AI summary
            logger.info(f"Generating summary for note from user {user_id}")
            summary = self.summarizer.summarize(note_text)
            
            # Save note to database
            note = self.notes_manager.add_note(
                content=note_text,
                summary=summary,
                user_id=user_id
            )
            
            # Add to vector store for semantic search
            # Combine content and summary for better search results
            search_text = f"{note_text} {summary}"
            self.vector_store.add_note(note.id, search_text)
            
            # Find related notes
            similar_notes = self.vector_store.find_similar_notes(note.id, k=3)
            
            # Prepare response
            response = f"""
✅ **Note saved successfully!**

📝 **Summary:**
{summary}

🔗 **Related notes found:** {len(similar_notes)}
            """
            
            # Add related notes if any
            if similar_notes:
                response += "\n\n**Similar notes:**\n"
                for note_id, similarity in similar_notes:
                    related_note = self.notes_manager.get_note_by_id(note_id)
                    if related_note:
                        # Format timestamp
                        note_date = datetime.fromisoformat(related_note.timestamp)
                        date_str = note_date.strftime("%b %d, %Y")
                        response += f"\n• {related_note.summary[:80]}... ({date_str})"
            
            # Delete processing message and send result
            await processing_msg.delete()
            await update.message.reply_text(response, parse_mode='Markdown')
            
            logger.info(f"Note {note.id} saved successfully for user {user_id}")
            
        except Exception as e:
            logger.error(f"Error saving note: {e}")
            await processing_msg.edit_text(
                "❌ Sorry, there was an error saving your note. Please try again."
            )
    
    async def search_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Handle /search command - semantic search through notes.
        
        Args:
            update: Telegram update object
            context: Callback context
        """
        if not context.args:
            await update.message.reply_text(
                "❌ Please provide a search query.\nUsage: `/search your query here`",
                parse_mode='Markdown'
            )
            return
        
        query = ' '.join(context.args)
        user_id = update.effective_user.id
        
        # Send searching message
        search_msg = await update.message.reply_text("🔍 Searching your notes...")
        
        try:
            # Check for time-based queries
            time_range = self._extract_time_range(query)
            
            # Perform semantic search
            search_results = self.vector_store.search(query, k=self.max_search_results)
            
            if not search_results:
                await search_msg.edit_text("📭 No notes found matching your query.")
                return
            
            # Filter results by user and optional time range
            filtered_results = []
            for note_id, similarity in search_results:
                note = self.notes_manager.get_note_by_id(note_id)
                
                if not note or note.user_id != user_id:
                    continue
                
                # Apply time filter if specified
                if time_range:
                    note_date = datetime.fromisoformat(note.timestamp)
                    if not (time_range[0] <= note_date <= time_range[1]):
                        continue
                
                filtered_results.append((note, similarity))
            
            if not filtered_results:
                await search_msg.edit_text("📭 No notes found matching your query and filters.")
                return
            
            # Format response
            response = f"🔍 **Found {len(filtered_results)} relevant notes:**\n\n"
            
            for i, (note, similarity) in enumerate(filtered_results, 1):
                note_date = datetime.fromisoformat(note.timestamp)
                date_str = note_date.strftime("%b %d, %Y %H:%M")
                
                # Show summary and beginning of content
                content_preview = note.content[:100]
                if len(note.content) > 100:
                    content_preview += "..."
                
                response += f"""
**{i}. {date_str}** (Match: {similarity:.0%})
📝 {note.summary}
💬 _{content_preview}_

---
                """
            
            await search_msg.edit_text(response, parse_mode='Markdown')
            logger.info(f"Search completed for user {user_id}: {len(filtered_results)} results")
            
        except Exception as e:
            logger.error(f"Error during search: {e}")
            await search_msg.edit_text(
                "❌ Sorry, there was an error searching your notes. Please try again."
            )
    
    def _extract_time_range(self, query: str) -> Optional[tuple]:
        """
        Extract time range from natural language query.
        
        Args:
            query: Search query that may contain time references
            
        Returns:
            Tuple of (start_date, end_date) or None if no time reference found
        """
        query_lower = query.lower()
        now = datetime.now()
        
        # Define time range patterns
        if 'last week' in query_lower or 'past week' in query_lower:
            start_date = now - timedelta(days=7)
            return (start_date, now)
        
        elif 'last month' in query_lower or 'past month' in query_lower:
            start_date = now - timedelta(days=30)
            return (start_date, now)
        
        elif 'yesterday' in query_lower:
            start_date = now - timedelta(days=1)
            end_date = now - timedelta(days=1)
            return (start_date.replace(hour=0, minute=0, second=0),
                   end_date.replace(hour=23, minute=59, second=59))
        
        elif 'today' in query_lower:
            start_date = now.replace(hour=0, minute=0, second=0)
            return (start_date, now)
        
        elif 'this week' in query_lower:
            start_date = now - timedelta(days=now.weekday())
            return (start_date.replace(hour=0, minute=0, second=0), now)
        
        elif 'this month' in query_lower:
            start_date = now.replace(day=1, hour=0, minute=0, second=0)
            return (start_date, now)
        
        elif 'this year' in query_lower:
            start_date = now.replace(month=1, day=1, hour=0, minute=0, second=0)
            return (start_date, now)
        
        return None
    
    async def recent_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Handle /recent command - show recent notes.
        
        Args:
            update: Telegram update object
            context: Callback context
        """
        user_id = update.effective_user.id
        
        # Get recent notes
        recent_notes = self.notes_manager.get_recent_notes(user_id, limit=10)
        
        if not recent_notes:
            await update.message.reply_text("📭 You don't have any notes yet. Send me a message to create one!")
            return
        
        # Format response
        response = f"📚 **Your {len(recent_notes)} Most Recent Notes:**\n\n"
        
        for i, note in enumerate(recent_notes, 1):
            note_date = datetime.fromisoformat(note.timestamp)
            date_str = note_date.strftime("%b %d, %Y %H:%M")
            
            response += f"""
**{i}. {date_str}**
📝 {note.summary}

---
            """
        
        await update.message.reply_text(response, parse_mode='Markdown')
    
    async def stats_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Handle /stats command - show user statistics.
        
        Args:
            update: Telegram update object
            context: Callback context
        """
        user_id = update.effective_user.id
        
        # Get statistics
        total_notes = self.notes_manager.get_note_count(user_id)
        all_user_notes = self.notes_manager.get_all_notes(user_id)
        
        if not all_user_notes:
            await update.message.reply_text("📊 No statistics yet. Start by adding some notes!")
            return
        
        # Calculate stats
        first_note_date = datetime.fromisoformat(all_user_notes[-1].timestamp)
        last_note_date = datetime.fromisoformat(all_user_notes[0].timestamp)
        days_active = (datetime.now() - first_note_date).days + 1
        
        total_chars = sum(len(note.content) for note in all_user_notes)
        avg_note_length = total_chars // total_notes if total_notes > 0 else 0
        
        # Format response
        response = f"""
📊 **Your Note Statistics:**

📝 **Total Notes:** {total_notes}
📏 **Average Note Length:** {avg_note_length} characters
📅 **Days Active:** {days_active}
📈 **Notes per Day:** {total_notes / days_active:.1f}

🗓 **First Note:** {first_note_date.strftime("%b %d, %Y")}
🕐 **Last Note:** {last_note_date.strftime("%b %d, %Y %H:%M")}

🔍 **Vector Store Size:** {self.vector_store.get_index_size()} embeddings

Keep up the great work! 🎉
        """
        
        await update.message.reply_text(response, parse_mode='Markdown')
    
    async def error_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Handle errors in the bot.
        
        Args:
            update: Telegram update object
            context: Callback context containing error info
        """
        logger.error(f"Update {update} caused error {context.error}")
        
        if update and update.effective_message:
            await update.effective_message.reply_text(
                "⚠️ An error occurred while processing your request. Please try again later."
            )
    
    def run(self):
        """
        Start the bot and begin polling for updates.
        """
        logger.info("Starting bot...")
        
        # Create application
        application = Application.builder().token(self.token).build()
        
        # Register command handlers
        application.add_handler(CommandHandler("start", self.start_command))
        application.add_handler(CommandHandler("help", self.help_command))
        application.add_handler(CommandHandler("note", self.note_command))
        application.add_handler(CommandHandler("search", self.search_command))
        application.add_handler(CommandHandler("recent", self.recent_command))
        application.add_handler(CommandHandler("stats", self.stats_command))
        
        # Register message handler for regular text (treat as notes)
        application.add_handler(
            MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_message)
        )
        
        # Register error handler
        application.add_error_handler(self.error_handler)
        
        # Start polling
        logger.info("Bot is running! Press Ctrl+C to stop.")
        application.run_polling(allowed_updates=Update.ALL_TYPES)


def main():
    """
    Main entry point for the application.
    """
    try:
        bot = SmartNotesBot()
        bot.run()
    except KeyboardInterrupt:
        logger.info("Bot stopped by user")
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        raise


if __name__ == "__main__":
    main()

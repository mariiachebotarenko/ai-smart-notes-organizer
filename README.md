# 🤖 AI Smart Notes Organizer

An intelligent Telegram bot for managing notes with AI-powered summarization and semantic search capabilities.

## ✨ Features

- 📝 **Automatic Note Saving** - Simply send any text to the bot
- 🧠 **AI Summarization** - Every note is automatically summarized using advanced AI models
- 🔍 **Semantic Search** - Find notes by meaning, not just keywords
- 🔗 **Related Notes Discovery** - Automatically find connected notes
- ⏰ **Time-Based Queries** - Search like "What did I write about marketing last month?"
- 💾 **Local Storage** - All notes saved securely on your computer
- 🚀 **Free AI Models** - Uses Hugging Face transformers (no API costs)
- 📊 **FAISS Vector Database** - Fast and efficient semantic search

## 🏗️ Architecture

The project consists of several modular components:

```
ai-smart-notes-organizer/
├── bot.py                 # Main Telegram bot application
├── notes_manager.py       # Note storage and retrieval (JSON-based)
├── vector_store.py        # FAISS vector database for semantic search
├── ai_summarizer.py       # AI-powered text summarization
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── .gitignore            # Git ignore rules
├── BRD.md                # Business Requirements Document
├── README.md             # This file
└── data/                 # Created automatically
    ├── notes.json        # Notes storage
    └── faiss_index/      # Vector embeddings
```

## 📋 Prerequisites

- Python 3.8 or higher (preferred Python 3.11.7)
- Telegram account
- 2-3 GB free disk space (for AI models)
- Internet connection (for initial model download)

## 🚀 Installation

### Step 1: Clone or Download the Project

```bash
cd ai-smart-notes-organizer
```

### Step 2: Create Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note:** First installation may take 5-10 minutes as it downloads AI models (~1-2 GB).

### Step 4: Create Telegram Bot

1. Open Telegram and search for `@BotFather`
2. Send `/newbot` command
3. Follow instructions to choose a name and username
4. Copy the bot token (looks like: `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`)

### Step 5: Configure Environment

1. Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```
   
2. Edit `.env` file and add your bot token:
   ```env
   TELEGRAM_BOT_TOKEN=your_bot_token_here
   ```

### Step 6: Run the Bot

```bash
python bot.py
```

You should see:
```
INFO - Initializing AI Smart Notes Organizer Bot...
INFO - Loading embedding model: all-MiniLM-L6-v2
INFO - Summarization model loaded successfully
INFO - Bot is running! Press Ctrl+C to stop.
```

## 📱 Usage

### Basic Commands

| Command | Description | Example |
|---------|-------------|---------|
| `/start` | Start the bot and see welcome message | `/start` |
| `/help` | Display help and available commands | `/help` |
| `/note <text>` | Explicitly save a note | `/note Meeting notes: Discuss Q1 goals` |
| `/search <query>` | Search notes semantically | `/search marketing ideas` |
| `/recent` | Show 10 most recent notes | `/recent` |
| `/stats` | View your statistics | `/stats` |

### Quick Start Guide

1. **Add a Note** - Just send any text message:
   ```
   Today I learned about Python decorators. They are functions that modify other functions.
   ```

2. **Search Notes** - Use natural language:
   ```
   /search Python programming concepts
   ```

3. **Time-Based Search**:
   ```
   /search What did I write about Python last week?
   ```

4. **View Recent Notes**:
   ```
   /recent
   ```

### Advanced Search Examples

- `"marketing strategies"` - Find notes about marketing
- `"What did I write about AI last month?"` - Time-based semantic search
- `"yesterday's meeting notes"` - Recent notes from specific day
- `"project ideas this week"` - Weekly summary

## 🧪 Testing Individual Components

### Test AI Summarizer
```bash
python ai_summarizer.py
```

### Test Notes Manager
```python
from notes_manager import NotesManager
nm = NotesManager()
note = nm.add_note("Test note", "Test summary", 123456)
print(nm.get_all_notes())
```

### Test Vector Store
```python
from vector_store import VectorStore
vs = VectorStore()
vs.add_note("note_1", "Python is a programming language")
results = vs.search("coding in Python", k=5)
print(results)
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `TELEGRAM_BOT_TOKEN` | Your bot token from BotFather | **Required** |
| `LOG_LEVEL` | Logging level (DEBUG, INFO, WARNING, ERROR) | `INFO` |
| `MAX_SEARCH_RESULTS` | Maximum search results to return | `5` |

### Model Configuration

You can modify AI models in the code:

**Summarization Model** (in `ai_summarizer.py`):
- Default: `sshleifer/distilbart-cnn-12-6` (faster)
- Alternative: `facebook/bart-large-cnn` (more accurate but slower)

**Embedding Model** (in `vector_store.py`):
- Default: `all-MiniLM-L6-v2` (balanced)
- Alternative: `all-mpnet-base-v2` (more accurate, slower)

## 📊 Data Storage

### Notes Storage
- **Location:** `data/notes.json`
- **Format:** JSON array of note objects
- **Backup:** Automatically saved after each operation

### Vector Index
- **Location:** `data/faiss_index/`
- **Files:**
  - `index.faiss` - FAISS vector index
  - `note_mapping.pkl` - Note ID mappings

### Data Backup

To backup your notes:
```bash
# Backup notes
copy data\notes.json backup_notes.json

# Backup vector index
xcopy data\faiss_index backup_faiss_index\ /E
```

## 🐛 Troubleshooting

### Issue: "TELEGRAM_BOT_TOKEN not found"
**Solution:** Make sure `.env` file exists and contains your token.

### Issue: Model download fails
**Solution:** Check internet connection. Models are downloaded from Hugging Face on first run.

### Issue: "No module named 'telegram'"
**Solution:** Activate virtual environment and run `pip install -r requirements.txt`

### Issue: Search returns no results
**Solution:** Make sure you've added notes first. The vector store needs at least one note.

### Issue: Bot doesn't respond
**Solution:** 
1. Check if bot is running (`python bot.py`)
2. Verify token is correct in `.env`
3. Check logs for error messages

### Issue: Out of memory
**Solution:** Use smaller models:
- Change to `sshleifer/distilbart-cnn-12-6` for summarization
- Change to `all-MiniLM-L6-v2` for embeddings

## 🔒 Security

- ✅ Bot token stored in `.env` file (not in code)
- ✅ `.env` file excluded from git (in `.gitignore`)
- ✅ All data stored locally (no cloud uploads)
- ✅ User-specific note isolation

**Important:** Never share your `.env` file or bot token publicly!

## 📈 Performance

- **Note Storage:** Instant (< 100ms)
- **AI Summarization:** 1-3 seconds per note
- **Search Query:** < 1 second (up to 10,000 notes)
- **Memory Usage:** ~500MB-2GB (depending on models)

## 🛣️ Roadmap

- [ ] Multi-language support
- [ ] Voice note transcription
- [ ] Note tags and categories
- [ ] Export to PDF/Markdown
- [ ] Scheduled reminders
- [ ] Note templates
- [ ] Advanced analytics dashboard

## 📄 Documentation

- **BRD Document:** See [BRD.md](BRD.md) for detailed business requirements
- **API Documentation:** Code includes comprehensive docstrings
- **Architecture:** Modular design with separated concerns

## 🤝 Contributing

This is a personal project, but suggestions are welcome! To suggest improvements:

1. Test the change thoroughly
2. Ensure code follows existing style
3. Add comments for complex logic
4. Update documentation if needed

## 📝 Code Structure

### bot.py
Main application entry point. Handles Telegram interactions and coordinates all components.

### notes_manager.py
Manages CRUD operations for notes with JSON persistence.

### vector_store.py
FAISS-based semantic search with sentence transformer embeddings.

### ai_summarizer.py
Hugging Face transformer pipeline for text summarization.

## 🔄 Updates

To update dependencies:
```bash
pip install --upgrade -r requirements.txt
```

## 🧹 Maintenance

### Clear All Data
```bash
# Delete notes
del data\notes.json

# Delete vector index
rmdir /S data\faiss_index
```

### Rebuild Vector Index
If search becomes slow or corrupted:
```python
from notes_manager import NotesManager
from vector_store import VectorStore

nm = NotesManager()
vs = VectorStore()

# Rebuild from all notes
notes_data = [(n.id, f"{n.content} {n.summary}") for n in nm.get_all_notes()]
vs.rebuild_index(notes_data)
```

## ⚙️ System Requirements

### Minimum:
- **CPU:** Dual-core processor
- **RAM:** 4 GB
- **Storage:** 3 GB free space
- **OS:** Windows 10/11, macOS 10.14+, or Linux

### Recommended:
- **CPU:** Quad-core processor or better
- **RAM:** 8 GB or more
- **Storage:** 5 GB free space (SSD preferred)
- **GPU:** Optional (CUDA-compatible for faster AI processing)

## 📞 Support

If you encounter issues:

1. Check the **Troubleshooting** section above
2. Review logs in the console output
3. Verify all dependencies are installed correctly
4. Ensure Python version is 3.8 or higher

## 📜 License

This project is provided as-is for personal use.

## 🙏 Acknowledgments

- **Hugging Face** - For free AI models and transformers library
- **Facebook Research** - For FAISS vector search library
- **python-telegram-bot** - For excellent Telegram bot framework
- **Sentence Transformers** - For embedding models

## 🎓 Learning Resources

- [Telegram Bot API](https://core.telegram.org/bots/api)
- [FAISS Documentation](https://github.com/facebookresearch/faiss/wiki)
- [Hugging Face Models](https://huggingface.co/models)
- [Sentence Transformers](https://www.sbert.net/)

---

**Happy Note Taking! 📝✨**

For questions or issues, check the logs or review the BRD document for detailed specifications.

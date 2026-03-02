# 📁 Project Structure

Complete overview of the AI Smart Notes Organizer project files and organization.

## Directory Structure

```
ai-smart-notes-organizer/
│
├── 📄 bot.py                    # Main Telegram bot application
├── 📄 notes_manager.py          # Note storage and management
├── 📄 vector_store.py           # FAISS vector database
├── 📄 ai_summarizer.py          # AI text summarization
├── 📄 config.py                 # Configuration management
├── 📄 utils.py                  # Utility helper functions
├── 📄 __init__.py               # Package initialization
│
├── 📄 test_components.py        # Component testing script
│
├── 📄 requirements.txt          # Python dependencies
├── 📄 .env.example              # Environment variables template
├── 📄 .env                      # Your secrets (not in git)
├── 📄 .gitignore                # Git ignore rules
│
├── 📄 README.md                 # Main documentation
├── 📄 QUICKSTART.md             # Quick setup guide
├── 📄 BRD.md                    # Business requirements
├── 📄 PROJECT_STRUCTURE.md      # This file
│
├── 🔧 start.bat                 # Windows startup script
├── 🔧 start.sh                  # Linux/Mac startup script
│
├── 📁 data/                     # Created at runtime
│   ├── notes.json               # Stored notes
│   └── faiss_index/             # Vector embeddings
│       ├── index.faiss          # FAISS index file
│       └── note_mapping.pkl     # Note ID mappings
│
└── 📁 venv/                     # Virtual environment (created by you)
    └── ...                      # Python packages
```

## Core Components

### 🤖 bot.py
**Purpose:** Main application entry point  
**Responsibilities:**
- Telegram bot initialization
- Command handling (/start, /help, /note, /search, etc.)
- User interaction and message processing
- Coordination between all components

**Key Classes:**
- `SmartNotesBot` - Main bot orchestrator

**Commands Handled:**
- `/start` - Welcome and introduction
- `/help` - Command reference
- `/note <text>` - Save a note
- `/search <query>` - Semantic search
- `/recent` - Show recent notes
- `/stats` - Display statistics

### 📝 notes_manager.py
**Purpose:** Note storage and retrieval  
**Responsibilities:**
- CRUD operations for notes
- Local JSON file persistence
- Date range filtering
- Note statistics

**Key Classes:**
- `NotesManager` - Note management operations
- `Note` - Data class for note objects

**Key Methods:**
- `add_note()` - Create new note
- `get_note_by_id()` - Retrieve specific note
- `get_recent_notes()` - Get latest notes
- `get_notes_by_date_range()` - Filter by date
- `search_notes_by_keyword()` - Simple keyword search

### 🔍 vector_store.py
**Purpose:** Semantic search with FAISS  
**Responsibilities:**
- Vector embedding generation
- FAISS index management
- Similarity search
- Index persistence

**Key Classes:**
- `VectorStore` - FAISS operations wrapper

**Key Methods:**
- `add_note()` - Add note embedding to index
- `search()` - Semantic search by query
- `find_similar_notes()` - Find related notes
- `rebuild_index()` - Reconstruct index

**Technologies:**
- FAISS (Facebook AI Similarity Search)
- sentence-transformers (all-MiniLM-L6-v2)

### 🧠 ai_summarizer.py
**Purpose:** AI-powered text summarization  
**Responsibilities:**
- Text summarization using transformers
- Batch summarization
- Fallback to extractive summarization

**Key Classes:**
- `AISummarizer` - Summarization engine

**Key Methods:**
- `summarize()` - Generate summary
- `batch_summarize()` - Process multiple texts
- `summarize_with_keywords()` - Summary with metadata

**Models Used:**
- Primary: sshleifer/distilbart-cnn-12-6 (smaller, faster)
- Alternative: facebook/bart-large-cnn (more accurate)

### ⚙️ config.py
**Purpose:** Centralized configuration  
**Responsibilities:**
- Environment variable loading
- Configuration validation
- Default values management

**Key Classes:**
- `BotConfig` - Configuration data class

**Configuration Options:**
- Bot token and credentials
- Model selections
- Search parameters
- Note length limits

### 🛠️ utils.py
**Purpose:** Common utility functions  
**Responsibilities:**
- Text formatting and cleaning
- Date/time parsing and formatting
- Text processing helpers

**Key Functions:**
- `format_timestamp()` - Human-readable dates
- `get_relative_time()` - "2 hours ago" format
- `truncate_text()` - Smart text truncation
- `extract_hashtags()` - Parse hashtags
- `parse_date_range()` - Natural language dates

## Data Files

### 📄 notes.json
**Location:** `data/notes.json`  
**Format:** JSON array  
**Structure:**
```json
[
  {
    "id": "note_0_20260223143052",
    "content": "Original note text",
    "summary": "AI-generated summary",
    "timestamp": "2026-02-23T14:30:52.123456",
    "user_id": 123456789
  }
]
```

### 📄 index.faiss
**Location:** `data/faiss_index/index.faiss`  
**Format:** Binary (FAISS native)  
**Contents:** Vector embeddings for all notes

### 📄 note_mapping.pkl
**Location:** `data/faiss_index/note_mapping.pkl`  
**Format:** Python pickle  
**Contents:** List mapping FAISS indices to note IDs

## Configuration Files

### 📄 .env
**Purpose:** Environment secrets  
**Contents:**
```env
TELEGRAM_BOT_TOKEN=your_token_here
LOG_LEVEL=INFO
MAX_SEARCH_RESULTS=5
```

**⚠️ Security:** Never commit this file!

### 📄 .env.example
**Purpose:** Configuration template  
**Usage:** Copy to `.env` and fill in values

### 📄 requirements.txt
**Purpose:** Python dependencies  
**Key Packages:**
```
python-telegram-bot==20.7
transformers==4.36.2
sentence-transformers==2.2.2
faiss-cpu==1.7.4
torch==2.1.2
python-dotenv==1.0.0
```

## Documentation Files

### 📄 README.md
**Purpose:** Main project documentation  
**Sections:**
- Features overview
- Installation instructions
- Usage guide
- Troubleshooting
- Configuration options

### 📄 QUICKSTART.md
**Purpose:** Fast setup guide  
**Focus:** Get running in 5 minutes

### 📄 BRD.md
**Purpose:** Business Requirements Document  
**Contents:**
- Functional requirements
- Non-functional requirements
- User stories
- System architecture
- Success criteria

## Scripts

### 🔧 start.bat (Windows)
**Purpose:** Automated setup and launch  
**Features:**
- Check Python installation
- Create virtual environment
- Install dependencies
- Configure .env file
- Start bot

### 🔧 start.sh (Linux/Mac)
**Purpose:** Same as start.bat for Unix systems  
**Usage:** `chmod +x start.sh && ./start.sh`

### 🔧 test_components.py
**Purpose:** System health check  
**Tests:**
1. Environment variables
2. Notes Manager
3. AI Summarizer
4. Vector Store (FAISS)
5. Component integration
6. Dependencies

## Data Flow

### Adding a Note
```
User Message → bot.py
    ↓
ai_summarizer.py (generate summary)
    ↓
notes_manager.py (save to JSON)
    ↓
vector_store.py (add to FAISS)
    ↓
Response to User
```

### Searching Notes
```
User Query → bot.py
    ↓
vector_store.py (semantic search)
    ↓
notes_manager.py (retrieve full notes)
    ↓
utils.py (format results)
    ↓
Response to User
```

## Module Dependencies

```
bot.py
├── notes_manager.py
├── vector_store.py
│   └── sentence_transformers
│       └── torch
├── ai_summarizer.py
│   └── transformers
│       └── torch
├── config.py
│   └── python-dotenv
└── utils.py

vector_store.py
├── faiss
├── sentence_transformers
└── numpy

ai_summarizer.py
├── transformers
└── torch

notes_manager.py
└── (standard library only)
```

## File Size Expectations

| Component | Approximate Size |
|-----------|-----------------|
| Python files | ~50 KB total |
| notes.json | Varies (grows with use) |
| FAISS index | ~500 bytes per note |
| AI models (cached) | ~1-2 GB (one-time) |
| Requirements | ~3 GB installed |

## Development Workflow

### Making Changes

1. **Modify Code**
   - Edit relevant .py file
   - Add comments for clarity

2. **Test Locally**
   ```bash
   python test_components.py
   ```

3. **Run Bot**
   ```bash
   python bot.py
   ```

4. **Validate**
   - Test with actual Telegram messages
   - Check logs for errors

### Adding Features

1. **Update relevant module** (notes_manager, vector_store, etc.)
2. **Update bot.py** to expose new functionality
3. **Add tests** to test_components.py
4. **Update documentation** (README.md)

## Backup Strategy

### What to Backup

✅ **Critical:**
- `data/notes.json` - Your actual notes
- `data/faiss_index/` - Search index
- `.env` - Your configuration

❌ **Don't Backup:**
- `venv/` - Can be recreated
- `__pycache__/` - Generated files
- Downloaded models (in cache) - Can be re-downloaded

### Backup Commands

```bash
# Windows
xcopy data backup_data /E /I
copy .env backup.env

# Linux/Mac
cp -r data backup_data
cp .env backup.env
```

## Maintenance

### Regular Tasks

**Weekly:**
- Check for updated dependencies
- Review logs for errors

**Monthly:**
- Backup notes data
- Clean up old logs

**As Needed:**
- Rebuild FAISS index if search degrades
- Update AI models for better performance

### Rebuild Index
```python
python -c "from rebuild_index import rebuild; rebuild()"
```

## Performance Considerations

| Operation | Time | Notes |
|-----------|------|-------|
| Add note | 1-3s | Includes AI summarization |
| Search | <1s | Up to 10,000 notes |
| Load index | <1s | On startup |
| Generate embedding | ~100ms | Per note |

## Resource Usage

| Resource | Usage |
|----------|-------|
| RAM | 500MB - 2GB |
| Disk | 3-5 GB |
| CPU | Moderate during AI ops |
| Network | Initial model download only |

## Security Considerations

### Protected Files
- `.env` - Excluded from git
- `data/` - Local storage only

### Best Practices
- Never commit `.env`
- Keep bot token secret
- Run on trusted machine
- Regular backups

## Extensibility

### Easy to Add

- ✅ New bot commands
- ✅ Additional AI models
- ✅ Custom search filters
- ✅ Export formats
- ✅ Statistics and analytics

### Integration Points

1. **New Commands:** Add to `bot.py`
2. **Storage Backends:** Modify `notes_manager.py`
3. **AI Models:** Update `ai_summarizer.py`
4. **Search Algorithms:** Extend `vector_store.py`

## Troubleshooting by File

| Issue | Check File |
|-------|-----------|
| Bot won't start | `.env`, `bot.py` |
| Notes not saving | `notes_manager.py`, `data/notes.json` |
| Search not working | `vector_store.py`, `data/faiss_index/` |
| AI errors | `ai_summarizer.py`, model cache |
| Commands fail | `bot.py` command handlers |

---

**Understanding this structure helps you:**
- 🔧 Customize the bot
- 🐛 Debug issues faster
- 📚 Learn the codebase
- 🚀 Add new features
- 💾 Maintain your data

For detailed code documentation, read the inline comments in each file!

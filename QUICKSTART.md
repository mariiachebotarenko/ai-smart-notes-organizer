# 🚀 Quick Start Guide

Get your AI Smart Notes Organizer running in 5 minutes!

## Prerequisites Checklist

- ✅ Python 3.8+ installed (preferred Python 3.11.7)
- ✅ Telegram account
- ✅ 3 GB free disk space
- ✅ Internet connection

## Step-by-Step Setup

### 1️⃣ Get Your Bot Token (2 minutes)

1. Open Telegram
2. Search for **@BotFather**
3. Send: `/newbot`
4. Answer the questions:
   - **Bot name**: `My Smart Notes` (or any name you like)
   - **Bot username**: `mysmartnotes_bot` (must end with 'bot')
5. **Copy the token** (looks like: `123456789:ABCdef...`)

### 2️⃣ Install Dependencies (5-10 minutes)

**Windows:**
```bash
# Open Command Prompt in the project folder
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

**macOS/Linux:**
```bash
# Open Terminal in the project folder
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**⏳ This will download ~2 GB of AI models. Be patient!**

### 3️⃣ Configure Your Bot (30 seconds)

1. Copy `.env.example` to `.env`:
   ```bash
   # Windows
   copy .env.example .env
   
   # macOS/Linux
   cp .env.example .env
   ```

2. Edit `.env` file and paste your token:
   ```env
   TELEGRAM_BOT_TOKEN=123456789:ABCdef...  # Your actual token here
   ```

### 4️⃣ Test Everything (1 minute)

```bash
python test_components.py
```

You should see:
```
✅ All tests passed! The bot is ready to run.
```

### 5️⃣ Start the Bot (5 seconds)

```bash
python bot.py
```

You should see:
```
INFO - Bot is running! Press Ctrl+C to stop.
```

## 🎉 Start Using Your Bot!

1. Open Telegram
2. Search for your bot username (e.g., `@mysmartnotes_bot`)
3. Click **Start** or send `/start`
4. Try it out:

```
Your first note about AI and machine learning!
```

The bot will:
- ✅ Save your note
- 🤖 Generate an AI summary
- 🔗 Find related notes (if any)

## 📝 Basic Usage Examples

### Save a Note
Just send any text:
```
Meeting with John: Discussed Q1 marketing strategy. 
Focus on social media and content marketing.
```

### Search Notes
```
/search marketing strategies
```

### Time-Based Search
```
/search What did I write about marketing last week?
```

### View Recent Notes
```
/recent
```

### View Statistics
```
/stats
```

## 🛟 Troubleshooting

### "TELEGRAM_BOT_TOKEN not found"
- Make sure `.env` file exists in the project folder
- Check that you pasted the token correctly (no spaces)
- Token should not have quotes around it

### "No module named 'telegram'"
- Make sure virtual environment is activated
- Run `pip install -r requirements.txt` again

### Bot doesn't respond
- Check if `python bot.py` is still running
- Verify your bot token is correct
- Try stopping (Ctrl+C) and starting again

### Models download slowly
- This is normal on first run (~2 GB download)
- Subsequent starts will be much faster
- Make sure you have stable internet

## ⚡ Quick Commands Reference

| What You Want | Command |
|---------------|---------|
| Save a note | Just type and send |
| Search notes | `/search <query>` |
| Recent notes | `/recent` |
| Statistics | `/stats` |
| Help | `/help` |

## 🎯 Pro Tips

1. **Natural Language**: Search like you talk
   - ✅ "What did I write about Python last month?"
   - ❌ "python keyword:last month"

2. **Be Specific**: More detail = better AI summaries
   - ✅ "Meeting: Discussed budget allocation for Q2 marketing campaign"
   - ❌ "Meeting notes"

3. **Regular Use**: More notes = better related note suggestions

4. **Time References**: Use natural time phrases
   - "last week", "yesterday", "this month"
   - "in January", "last year"

## 🔄 Easy Start Scripts

**Windows:**
```bash
start.bat
```

**macOS/Linux:**
```bash
chmod +x start.sh
./start.sh
```

These scripts handle everything automatically!

## 📚 Next Steps

- Read [README.md](README.md) for detailed documentation
- Check [BRD.md](BRD.md) for feature specifications
- Explore code files (heavily commented!)

## 💡 Example Session

```
You: Hey bot! /start

Bot: 👋 Hello! Welcome to AI Smart Notes Organizer!

You: I need to remember to buy groceries tomorrow

Bot: ✅ Note saved successfully!
📝 Summary: Need to buy groceries tomorrow
🔗 Related notes found: 0

You: Meeting notes: Discussed project timeline with team. 
     Launch date set for March 15th.

Bot: ✅ Note saved successfully!
📝 Summary: Meeting discussed project timeline, launch March 15th
🔗 Related notes found: 1
• Need to buy groceries tomorrow (Feb 23, 2026)

You: /search project timeline

Bot: 🔍 Found 1 relevant notes:
1. Feb 23, 2026 14:30 (Match: 95%)
📝 Meeting discussed project timeline, launch March 15th
💬 Meeting notes: Discussed project timeline with team...
```

## 🎊 You're All Set!

Your AI Smart Notes Organizer is ready to help you:
- 📝 Capture ideas instantly
- 🧠 Never forget important information
- 🔍 Find what you need, when you need it

**Happy note-taking! 🚀**

---

Need help? Check the troubleshooting section or review the logs when running `python bot.py`

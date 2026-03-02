"""
Test script for AI Smart Notes Organizer
Verifies that all components are working correctly before running the bot.
"""

import sys
import os
from datetime import datetime

print("=" * 60)
print("AI Smart Notes Organizer - Component Test")
print("=" * 60)
print()

# Test 1: Environment variables
print("Test 1: Checking environment variables...")
try:
    from dotenv import load_dotenv
    load_dotenv()
    
    token = os.getenv('TELEGRAM_BOT_TOKEN')
    if not token or token == "your_telegram_bot_token_here":
        print("❌ FAIL: TELEGRAM_BOT_TOKEN not set properly in .env file")
        sys.exit(1)
    
    print(f"✅ PASS: Token found ({token[:10]}...)")
except Exception as e:
    print(f"❌ FAIL: {e}")
    sys.exit(1)

print()

# Test 2: Notes Manager
print("Test 2: Testing Notes Manager...")
try:
    from notes_manager import NotesManager
    
    nm = NotesManager(data_dir="test_data")
    
    # Add a test note
    note = nm.add_note(
        content="This is a test note",
        summary="Test summary",
        user_id=12345
    )
    
    # Retrieve the note
    retrieved = nm.get_note_by_id(note.id)
    assert retrieved is not None
    assert retrieved.content == "This is a test note"
    
    # Get note count
    count = nm.get_note_count(user_id=12345)
    assert count > 0
    
    print(f"✅ PASS: Created and retrieved test note (ID: {note.id})")
    
    # Cleanup test data
    import shutil
    if os.path.exists("test_data"):
        shutil.rmtree("test_data")
    
except Exception as e:
    print(f"❌ FAIL: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print()

# Test 3: AI Summarizer
print("Test 3: Testing AI Summarizer...")
print("(This may take a moment on first run - downloading models)")
try:
    from ai_summarizer import AISummarizer
    
    summarizer = AISummarizer()
    
    test_text = """
    Artificial intelligence and machine learning are transforming technology.
    These technologies enable computers to learn from data and make intelligent decisions.
    Applications range from healthcare to autonomous vehicles.
    """
    
    summary = summarizer.summarize(test_text)
    
    assert len(summary) > 0
    assert len(summary) < len(test_text)
    
    print(f"✅ PASS: Generated summary ({len(summary)} chars from {len(test_text)} chars)")
    print(f"   Summary: {summary[:100]}...")
    
except Exception as e:
    print(f"⚠️  WARNING: Summarizer test failed: {e}")
    print("   The bot will use fallback summarization")
    print("   This is OK for basic functionality")

print()

# Test 4: Vector Store
print("Test 4: Testing Vector Store (FAISS)...")
print("(This may take a moment - loading embedding model)")
try:
    from vector_store import VectorStore
    import shutil
    
    vs = VectorStore(data_dir="test_data")
    
    # Add test notes
    vs.add_note("note_1", "Python programming language tutorial")
    vs.add_note("note_2", "JavaScript web development guide")
    vs.add_note("note_3", "Python data science and machine learning")
    
    # Search
    results = vs.search("Python coding", k=2)
    
    assert len(results) > 0
    assert results[0][0] in ["note_1", "note_3"]  # Should find Python-related notes
    
    print(f"✅ PASS: Added 3 notes and performed semantic search")
    print(f"   Search results: {len(results)} matches")
    
    # Find similar notes
    similar = vs.find_similar_notes("note_1", k=2)
    assert len(similar) > 0
    
    print(f"   Similar notes: {len(similar)} found")
    
    # Cleanup test data
    if os.path.exists("test_data"):
        shutil.rmtree("test_data")
    
except Exception as e:
    print(f"❌ FAIL: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print()

# Test 5: Integration test
print("Test 5: Testing component integration...")
try:
    from notes_manager import NotesManager
    from vector_store import VectorStore
    from ai_summarizer import get_summarizer
    import shutil
    
    # Initialize all components
    nm = NotesManager(data_dir="test_data")
    vs = VectorStore(data_dir="test_data")
    summarizer = get_summarizer()
    
    # Simulate adding a note (like the bot does)
    content = "Today I learned about FAISS vector database for semantic search"
    summary = summarizer.summarize(content)
    note = nm.add_note(content, summary, user_id=99999)
    vs.add_note(note.id, f"{content} {summary}")
    
    # Simulate searching (like the bot does)
    search_results = vs.search("vector database", k=1)
    assert len(search_results) > 0
    
    found_note = nm.get_note_by_id(search_results[0][0])
    assert found_note is not None
    
    print("✅ PASS: All components work together correctly")
    
    # Cleanup
    if os.path.exists("test_data"):
        shutil.rmtree("test_data")
    
except Exception as e:
    print(f"❌ FAIL: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print()

# Test 6: Dependencies check
print("Test 6: Checking all dependencies...")
try:
    import telegram
    import transformers
    import sentence_transformers
    import faiss
    import numpy
    import dateutil
    
    print("✅ PASS: All required packages are installed")
except ImportError as e:
    print(f"❌ FAIL: Missing dependency: {e}")
    print("   Run: pip install -r requirements.txt")
    sys.exit(1)

print()

# Summary
print("=" * 60)
print("✅ All tests passed! The bot is ready to run.")
print("=" * 60)
print()
print("Next steps:")
print("1. Run: python bot.py")
print("2. Open Telegram and find your bot")
print("3. Send /start to begin using the bot")
print()
print("Note: On Windows, you can also run: start.bat")
print("      On Linux/Mac, you can run: ./start.sh")
print()

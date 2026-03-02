#!/bin/bash
# Quick Start Script for AI Smart Notes Organizer (Linux/macOS)
# This script helps you set up and run the bot quickly

echo "========================================"
echo "AI Smart Notes Organizer - Quick Start"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 is not installed"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

echo "[OK] Python is installed"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "[INFO] Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "[ERROR] Failed to create virtual environment"
        exit 1
    fi
    echo "[OK] Virtual environment created"
else
    echo "[OK] Virtual environment already exists"
fi
echo ""

# Activate virtual environment
echo "[INFO] Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to activate virtual environment"
    exit 1
fi
echo "[OK] Virtual environment activated"
echo ""

# Check if requirements are installed
if ! pip show python-telegram-bot &> /dev/null; then
    echo "[INFO] Installing dependencies (this may take 5-10 minutes)..."
    echo "[INFO] Downloading AI models... Please be patient."
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "[ERROR] Failed to install dependencies"
        exit 1
    fi
    echo "[OK] Dependencies installed successfully"
else
    echo "[OK] Dependencies already installed"
fi
echo ""

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "[WARNING] .env file not found"
    echo ""
    if [ -f ".env.example" ]; then
        echo "[INFO] Creating .env file from template..."
        cp .env.example .env
        echo "[INFO] Please edit .env file and add your TELEGRAM_BOT_TOKEN"
        echo ""
        echo "To get a bot token:"
        echo "1. Open Telegram and search for @BotFather"
        echo "2. Send /newbot command"
        echo "3. Follow instructions to create your bot"
        echo "4. Copy the token and paste it in .env file"
        echo ""
        echo "Opening .env file in default editor..."
        ${EDITOR:-nano} .env
        echo ""
        echo "[INFO] After saving your token, run this script again."
        exit 0
    else
        echo "[ERROR] .env.example file not found"
        exit 1
    fi
else
    echo "[OK] .env file exists"
fi
echo ""

# Check if token is set in .env
if grep -q "your_telegram_bot_token_here" .env; then
    echo "[ERROR] Please set your TELEGRAM_BOT_TOKEN in .env file"
    echo "Opening .env file..."
    ${EDITOR:-nano} .env
    echo ""
    echo "After saving your token, run this script again."
    exit 1
fi
echo ""

# Create data directory if it doesn't exist
if [ ! -d "data" ]; then
    echo "[INFO] Creating data directory..."
    mkdir data
    echo "[OK] Data directory created"
fi
echo ""

echo "========================================"
echo "Starting AI Smart Notes Organizer Bot"
echo "========================================"
echo ""
echo "The bot is now running!"
echo "Press Ctrl+C to stop the bot."
echo ""
echo "Open Telegram and start chatting with your bot!"
echo ""

# Run the bot
python bot.py

# If bot stops
echo ""
echo "Bot stopped."

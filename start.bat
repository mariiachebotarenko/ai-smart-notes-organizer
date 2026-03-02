@echo off
REM Quick Start Script for AI Smart Notes Organizer
REM This script helps you set up and run the bot quickly

echo ========================================
echo AI Smart Notes Organizer - Quick Start
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)

echo [OK] Python is installed
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo [INFO] Creating virtual environment...
    python -m venv venv
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to create virtual environment
        pause
        exit /b 1
    )
    echo [OK] Virtual environment created
) else (
    echo [OK] Virtual environment already exists
)
echo.

REM Activate virtual environment
echo [INFO] Activating virtual environment...
call venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo [ERROR] Failed to activate virtual environment
    pause
    exit /b 1
)
echo [OK] Virtual environment activated
echo.

REM Check if requirements are installed
pip show python-telegram-bot >nul 2>&1
if %errorlevel% neq 0 (
    echo [INFO] Installing dependencies (this may take 5-10 minutes)...
    echo [INFO] Downloading AI models... Please be patient.
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to install dependencies
        pause
        exit /b 1
    )
    echo [OK] Dependencies installed successfully
) else (
    echo [OK] Dependencies already installed
)
echo.

REM Check if .env file exists
if not exist ".env" (
    echo [WARNING] .env file not found
    echo.
    if exist ".env.example" (
        echo [INFO] Creating .env file from template...
        copy .env.example .env >nul
        echo [INFO] Please edit .env file and add your TELEGRAM_BOT_TOKEN
        echo.
        echo To get a bot token:
        echo 1. Open Telegram and search for @BotFather
        echo 2. Send /newbot command
        echo 3. Follow instructions to create your bot
        echo 4. Copy the token and paste it in .env file
        echo.
        echo Opening .env file in notepad...
        start notepad .env
        echo.
        echo [INFO] After saving your token, run this script again.
        pause
        exit /b 0
    ) else (
        echo [ERROR] .env.example file not found
        pause
        exit /b 1
    )
) else (
    echo [OK] .env file exists
)
echo.

REM Check if token is set in .env
findstr /C:"your_telegram_bot_token_here" .env >nul 2>&1
if %errorlevel% equ 0 (
    echo [ERROR] Please set your TELEGRAM_BOT_TOKEN in .env file
    echo Opening .env file...
    start notepad .env
    echo.
    echo After saving your token, run this script again.
    pause
    exit /b 1
)
echo.

REM Create data directory if it doesn't exist
if not exist "data\" (
    echo [INFO] Creating data directory...
    mkdir data
    echo [OK] Data directory created
)
echo.

echo ========================================
echo Starting AI Smart Notes Organizer Bot
echo ========================================
echo.
echo The bot is now running!
echo Press Ctrl+C to stop the bot.
echo.
echo Open Telegram and start chatting with your bot!
echo.

REM Run the bot
python bot.py

REM If bot stops
echo.
echo Bot stopped.
pause

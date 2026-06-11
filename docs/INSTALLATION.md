# Installation Guide

## Quick Start

### One-Command Install

```bash
curl -fsSL https://raw.githubusercontent.com/ratul112231/lobster-assistant/main/install.sh | bash
```

### Manual Install

```bash
# Clone repository
git clone https://github.com/ratul112231/lobster-assistant.git
cd lobster-assistant

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy configuration template
cp .env.example .env

# Edit .env with your tokens
nano .env

# Run setup
python setup.py

# Start the service
python -m src.main
```

## Platform Setup

### Discord
1. Go to https://discord.com/developers/applications
2. Click "New Application"
3. Go to "Bot" tab, click "Add Bot"
4. Copy the TOKEN
5. Paste in .env as `DISCORD_TOKEN`

### Telegram
1. Message @BotFather on Telegram
2. Use `/newbot` command
3. Copy the TOKEN provided
4. Paste in .env as `TELEGRAM_TOKEN`

### Slack
1. Go to https://api.slack.com/apps
2. Create New App
3. Go to "OAuth & Permissions"
4. Copy the Bot User OAuth Token
5. Paste in .env as `SLACK_TOKEN`

### WhatsApp
- Setup happens automatically when service starts
- Scan QR code shown in terminal

## Local AI Setup

### Install Ollama

**macOS/Linux:**
```bash
curl https://ollama.ai/install.sh | sh
```

**Windows:**
Download from https://ollama.ai/download

### Start Ollama

```bash
ollama serve
```

### Pull a Model

```bash
# In another terminal
ollama pull llama2
```

## Voice Setup

### Option 1: Whisper (Recommended - Offline)

```bash
pip install openai-whisper
whisper --version
```

### Option 2: Vosk (Lightweight)

```bash
pip install vosk
```

### Option 3: Google Cloud (Online)

Requires Google Cloud API credentials.

## Running the Service

```bash
python -m src.main
```

### Docker

```bash
cd docker
docker-compose up -d
```

## Troubleshooting

**Python not found?**
- Make sure Python 3.9+ is installed
- Check: `python3 --version`

**Cannot connect to Ollama?**
- Make sure Ollama is running: `ollama serve`
- Check port 11434 is accessible

**Discord bot not responding?**
- Check token in .env
- Verify bot has Message Content Intent enabled
- Check bot has proper permissions in server

**Virtual environment issues?**
```bash
rm -rf venv/
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Next Steps

1. Start the service: `python -m src.main`
2. Configure personality: Edit `config/config.yaml`
3. Setup mobile apps for voice
4. Read privacy guide: `docs/PRIVACY.md`

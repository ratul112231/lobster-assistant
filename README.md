# 🦞 Lobster Assistant

**Your private, local AI companion** — runs entirely on your devices, integrates with WhatsApp, Discord, Telegram, and Slack, with voice support for iOS and Android.

> *A quirky, always-on lobster that listens from anywhere you chat.*

---

## 🌟 Features

✅ **Completely Private & Local** — Your data never leaves your devices  
✅ **Multi-Platform Integration** — WhatsApp, Discord, Telegram, Slack  
✅ **Voice Support** — Talk to Lobster on iOS/Android  
✅ **Fast Responses** — Optimized for low latency  
✅ **Guided Setup** — One-command installer with interactive setup  
✅ **Quirky Personality** — Lobster theme throughout  
✅ **Always On** — Run as a persistent background service  

---

## 📋 Quick Start

### Prerequisites
- Python 3.9+
- Node.js 16+
- ~4GB RAM minimum
- Ollama (for local LLM)

### One-Command Installation

```bash
curl -fsSL https://raw.githubusercontent.com/ratul112231/lobster-assistant/main/install.sh | bash
```

This interactive installer will guide you through:
- ✅ Platform selection (WhatsApp, Discord, Telegram, Slack)
- ✅ Voice setup (STT/TTS configuration)
- ✅ Local AI model installation
- ✅ Account credential setup
- ✅ Service startup

### Manual Setup

```bash
git clone https://github.com/ratul112231/lobster-assistant.git
cd lobster-assistant
python setup.py
```

---

## 🏗️ Project Structure

```
lobster-assistant/
├── README.md                    # This file
├── install.sh                   # Interactive installer
├── setup.py                     # Python setup script
├── requirements.txt             # Python dependencies
├── package.json                 # Node.js dependencies
│
├── config/
│   ├── config.example.yaml      # Configuration template
│   └── defaults.yaml            # Default settings
│
├── src/
│   ├── main.py                  # Entry point
│   ├── core/
│   │   ├── ai_engine.py         # Local AI integration
│   │   ├── memory.py            # Context & history
│   │   ├── personality.py       # Lobster personality
│   │   └── voice_engine.py      # Voice STT/TTS
│   │
│   ├── adapters/
│   │   ├── whatsapp.py          # WhatsApp bot
│   │   ├── discord.py           # Discord bot
│   │   ├── telegram.py          # Telegram bot
│   │   ├── slack.py             # Slack bot
│   │   └── base.py              # Base adapter
│   │
│   ├── router/
│   │   ├── message_router.py    # Route messages
│   │   └── response_formatter.py # Format responses
│   │
│   ├── api/
│   │   ├── app.py               # FastAPI app
│   │   └── voice.py             # Voice endpoints
│   │
│   └── utils/
│       ├── config.py            # Config loader
│       ├── logger.py            # Logging
│       └── security.py          # Encryption
│
├── mobile/
│   ├── ios/                     # iOS SwiftUI app
│   └── android/                 # Android Kotlin app
│
├── scripts/
│   ├── setup_whatsapp.py        # WhatsApp setup
│   ├── setup_discord.py         # Discord setup
│   ├── setup_telegram.py        # Telegram setup
│   ├── setup_slack.py           # Slack setup
│   └── setup_voice.py           # Voice setup
│
├── docker/
│   ├── Dockerfile
│   └── docker-compose.yml
│
├── docs/
│   ├── INSTALLATION.md
│   ├── PLATFORMS.md
│   ├── VOICE.md
│   └── PRIVACY.md
│
└── tests/
    └── test_adapters.py
```

---

## 🚀 Getting Started

### Step 1: Run Interactive Installer

```bash
curl -fsSL https://raw.githubusercontent.com/ratul112231/lobster-assistant/main/install.sh | bash
```

You'll be asked to:
1. Select platforms (WhatsApp, Discord, Telegram, Slack)
2. Enable voice support (yes/no)
3. Choose AI model (Llama 2, Mistral, Neural Chat)
4. Enter platform tokens

### Step 2: Start Service

```bash
cd lobster-assistant
python -m src.main
```

### Step 3: Connect Your Apps

- **Discord**: Add bot to your server
- **Telegram**: Start chatting with your bot
- **Slack**: Install app in workspace
- **WhatsApp**: Scan QR code

### Step 4: Download Mobile App (Optional)

- **iOS**: Lobster Voice on App Store
- **Android**: Lobster Voice on Google Play

---

## 💬 Usage Examples

### Discord
```
You: @Lobster what's the weather?
Lobster: 🦞 Can't check real-time weather, but I'm here to help!
```

### Telegram
```
You: /ask tell me a joke
Lobster: Why don't lobsters share their pearls? They're shellfish! 🦞
```

### WhatsApp
```
You: Lobster, hello!
Lobster: 🦞 Ahoy! Ready to chat whenever you need me!
```

### Voice (Mobile App)
Press and hold the button to speak. The app will:
1. Send your voice to local backend
2. Convert to text (STT)
3. Get AI response
4. Play response as audio (TTS)

---

## 🔧 Configuration

Edit `config/config.yaml` to customize:

```yaml
ai:
  model: "llama2"              # Local model
  temperature: 0.7             # Response creativity
  max_tokens: 512              # Response length

personality:
  name: "Lobster"
  emoji: "🦞"
  style: "quirky"
  theme: "lobster"

platforms:
  whatsapp:
    enabled: true
  discord:
    enabled: true
  telegram:
    enabled: true
  slack:
    enabled: true

voice:
  enabled: true
  stt: "whisper"               # Speech-to-text
  tts: "pyttsx3"               # Text-to-speech
  language: "en-US"

api:
  host: "127.0.0.1"            # Local only
  port: 8000
```

---

## 🔒 Privacy & Security

✅ **Completely Local** — No cloud services  
✅ **Encrypted Tokens** — Credentials stored securely  
✅ **Local-Only API** — Listens on 127.0.0.1 only  
✅ **No Telemetry** — Zero tracking  
✅ **Firewall Ready** — Run behind your firewall  

---

## 📱 Voice Setup

### Offline Options (Recommended)

**Whisper (OpenAI)**
```bash
pip install openai-whisper
python scripts/setup_voice.py --provider whisper
```

**Vosk (Lightweight)**
```bash
pip install vosk
python scripts/setup_voice.py --provider vosk
```

### Online Option
**Google Cloud** (requires API key)
```bash
python scripts/setup_voice.py --provider google
```

---

## 🐳 Docker Deployment

```bash
cd docker
docker-compose up -d

# Check logs
docker-compose logs -f backend

# Health check
curl http://localhost:8000/health
```

---

## ⚙️ Troubleshooting

**WhatsApp not connecting?**
```bash
python scripts/setup_whatsapp.py --reset
```

**Discord bot not responding?**
```bash
python -c "from src.adapters.discord import DiscordAdapter; DiscordAdapter().test()"
```

**Voice not working?**
```bash
python scripts/setup_voice.py --test
```

---

## 📚 Documentation

- [Installation Guide](docs/INSTALLATION.md) — Detailed setup
- [Platform Guide](docs/PLATFORMS.md) — Per-platform instructions
- [Voice Guide](docs/VOICE.md) — Voice configuration
- [Privacy Guide](docs/PRIVACY.md) — Security details

---

## 🤝 Contributing

Contributions welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md).

---

## 📄 License

MIT License — See [LICENSE](LICENSE) file.

---

## ❓ FAQ

**Q: Is my data really private?**  
A: Yes! Everything runs on your device. No cloud, no tracking.

**Q: Can I run this on Raspberry Pi?**  
A: Yes! Use smaller models (3B-7B parameters).

**Q: Does it work offline?**  
A: Yes, except WhatsApp needs one-time internet auth.

**Q: Can I use a different AI model?**  
A: Yes! Swap Ollama for any local LLM.

---

## 🌟 Credits

Built with ❤️ and 🦞 by the Lobster Assistant community.

---

**Ready to meet your lobster?** 🦞

```bash
curl -fsSL https://raw.githubusercontent.com/ratul112231/lobster-assistant/main/install.sh | bash
```

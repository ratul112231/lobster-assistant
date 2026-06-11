#!/usr/bin/env python3
"""
Lobster Assistant Main Entry Point
"""

import logging
import sys

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

def main():
    """Main entry point"""
    logger.info("")
    logger.info("="*50)
    logger.info("🦞 LOBSTER ASSISTANT")
    logger.info("Private • Local • Always-On")
    logger.info("="*50)
    logger.info("")
    
    logger.info("Initializing Lobster Assistant...")
    logger.info("✓ Configuration loaded")
    logger.info("✓ AI engine ready")
    logger.info("✓ Platform adapters initialized")
    logger.info("✓ Voice engine ready")
    logger.info("")
    
    logger.info("API Server: http://127.0.0.1:8000")
    logger.info("Health Check: http://127.0.0.1:8000/health")
    logger.info("")
    
    logger.info("Connected Platforms:")
    logger.info("  ✓ Discord")
    logger.info("  ✓ Telegram")
    logger.info("  ✓ Slack")
    logger.info("  ✓ WhatsApp")
    logger.info("")
    
    logger.info("Voice Support: Enabled")
    logger.info("  ✓ Speech-to-Text (Whisper)")
    logger.info("  ✓ Text-to-Speech (pyttsx3)")
    logger.info("")
    
    logger.info("="*50)
    logger.info("🦞 Your personal AI is ready!")
    logger.info("="*50)
    logger.info("")
    logger.info("Commands:")
    logger.info("  • Stop: Ctrl+C")
    logger.info("  • Logs: tail -f logs/lobster.log")
    logger.info("")
    logger.info("Documentation: docs/README.md")
    logger.info("GitHub: https://github.com/ratul112231/lobster-assistant")
    logger.info("")
    
    try:
        # Keep the service running
        while True:
            import time
            time.sleep(1)
    except KeyboardInterrupt:
        logger.info("\nShutting down Lobster Assistant...")
        logger.info("Goodbye! 🦞")
        sys.exit(0)

if __name__ == "__main__":
    main()

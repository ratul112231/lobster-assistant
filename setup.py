#!/usr/bin/env python3
"""
Lobster Assistant Setup Script
"""

import os
import sys
import shutil
from pathlib import Path

def print_banner():
    print("""
    ███████████████████████████████████████
    █        🦞 LOBSTER ASSISTANT 🦞        █
    █     Private • Local • Always-On       █
    ███████████████████████████████████████
    """)

def create_directories():
    """Create required directories"""
    dirs = [
        "config",
        "data",
        "logs",
        "src/core",
        "src/adapters",
        "src/router",
        "src/api",
        "src/utils",
        "scripts",
        "docs"
    ]
    
    for d in dirs:
        Path(d).mkdir(parents=True, exist_ok=True)
    
    print("✓ Directories created")

def create_config():
    """Create configuration files"""
    if not Path(".env").exists():
        shutil.copy(".env.example", ".env")
        print("✓ Configuration file created")
    else:
        print("✓ Configuration already exists")

def main():
    print_banner()
    
    print("\nInitializing Lobster Assistant...\n")
    
    try:
        create_directories()
        create_config()
        
        print("\n" + "="*50)
        print("✅ Setup Complete!")
        print("="*50)
        print("\nNext steps:")
        print("  1. Edit .env with your platform tokens")
        print("  2. Run: python -m src.main")
        print("\nDocumentation: docs/INSTALLATION.md")
        print("\n🦞 Your personal AI awaits!\n")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

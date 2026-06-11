#!/bin/bash

# 🦞 Lobster Assistant Interactive Installer

set -e

# Colors
BLUE='\033[0;34m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Banner
clear
echo -e "${BLUE}"
echo "  ███████████████████████████████████████"
echo "  █        🦞 LOBSTER ASSISTANT 🦞        █"
echo "  █     Private • Local • Always-On       █"
echo "  ███████████████████████████████████████"
echo -e "${NC}"
echo ""

echo -e "${YELLOW}Checking prerequisites...${NC}"
echo ""

if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Install Python 3.9+"
    exit 1
fi

if ! command -v node &> /dev/null; then
    echo "❌ Node.js not found. Install Node.js 16+"
    exit 1
fi

echo -e "${GREEN}✓ Python $(python3 --version | cut -d' ' -f2)${NC}"
echo -e "${GREEN}✓ Node.js $(node --version)${NC}"
echo ""

# Clone if needed
if [ ! -f "README.md" ] || [ ! -d "src" ]; then
    echo -e "${YELLOW}Cloning Lobster Assistant...${NC}"
    git clone https://github.com/ratul112231/lobster-assistant.git
    cd lobster-assistant
    echo -e "${GREEN}✓ Repository cloned${NC}"
else
    echo -e "${GREEN}✓ Already in Lobster directory${NC}"
fi

echo ""
echo -e "${YELLOW}Installing dependencies...${NC}"

if [ ! -d "venv" ]; then
    python3 -m venv venv
fi

source venv/bin/activate
pip install --upgrade pip setuptools wheel > /dev/null 2>&1
pip install -r requirements.txt > /dev/null 2>&1

echo -e "${GREEN}✓ Python packages installed${NC}"
echo ""

echo -e "${GREEN}✅ Setup Complete!${NC}"
echo ""
echo "Next steps:"
echo "  1. cd lobster-assistant"
echo "  2. source venv/bin/activate"
echo "  3. cp .env.example .env"
echo "  4. Edit .env with your platform tokens"
echo "  5. python -m src.main"
echo ""
echo "Documentation: docs/INSTALLATION.md"
echo ""
echo "Ready to meet your lobster? 🦞"
echo ""

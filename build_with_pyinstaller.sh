#!/bin/bash
#
# Build script for creating a PyInstaller executable with ChromeDriver bundled
#

set -e  # Exit on error

echo "================================================"
echo "Building Wikipedia Scraper with PyInstaller"
echo "================================================"

# Check if ChromeDriver exists locally
if [ ! -f "chromedriver" ]; then
    echo ""
    echo "ChromeDriver not found. Downloading..."
    echo ""
    
    # Detect OS and architecture
    OS=$(uname -s)
    ARCH=$(uname -m)
    
    if [ "$OS" = "Linux" ]; then
        if [ "$ARCH" = "x86_64" ]; then
            PLATFORM="linux64"
        else
            echo "Unsupported architecture: $ARCH"
            exit 1
        fi
    elif [ "$OS" = "Darwin" ]; then
        if [ "$ARCH" = "arm64" ]; then
            PLATFORM="mac-arm64"
        else
            PLATFORM="mac-x64"
        fi
    else
        echo "Unsupported OS: $OS"
        exit 1
    fi
    
    echo "Detected platform: $PLATFORM"
    echo ""
    echo "Please download ChromeDriver manually from:"
    echo "https://googlechromelabs.github.io/chrome-for-testing/"
    echo ""
    echo "Or use this command to download (requires Chrome installed):"
    echo ""
    echo "  # Get your Chrome version:"
    echo "  google-chrome --version"
    echo ""
    echo "  # Download matching ChromeDriver and extract it to this directory"
    echo ""
    exit 1
else
    echo "✓ ChromeDriver found"
    chmod +x chromedriver
fi

# Install PyInstaller if not already installed
echo ""
echo "Installing PyInstaller..."
pip install pyinstaller

# Build the executable
echo ""
echo "Building executable..."
pyinstaller --onefile \
    --name wikipedia_scraper \
    --add-binary "chromedriver:." \
    --hidden-import selenium \
    wikipedia_scraper.py

echo ""
echo "================================================"
echo "Build complete!"
echo "================================================"
echo ""
echo "Executable location: dist/wikipedia_scraper"
echo ""
echo "To run: ./dist/wikipedia_scraper"
echo ""


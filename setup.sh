#!/bin/bash
# Setup script for NeuTTS-Air testing

set -e

echo "Setting up NeuTTS-Air testing environment..."

# Check Python version
python_version=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1,2)
echo "Python version: $python_version"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install espeak (required dependency)
if [[ "$OSTYPE" == "darwin"* ]]; then
    echo "Detected macOS. Installing espeak-ng via Homebrew..."
    if ! command -v brew &> /dev/null; then
        echo "Homebrew not found. Please install Homebrew first: https://brew.sh/"
        exit 1
    fi
    brew install espeak-ng
elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
    echo "Detected Linux. Installing espeak..."
    sudo apt-get update && sudo apt-get install -y espeak
else
    echo "Unsupported OS. Please install espeak manually."
    exit 1
fi

# Clone neutts-air repo if not already present
if [ ! -d "neutts-air" ]; then
    echo "Cloning neutts-air repository..."
    git clone https://github.com/neuphonic/neutts-air.git
fi

# Install dependencies
echo "Installing dependencies..."
cd neutts-air
pip install -r requirements.txt
cd ..

# Install our test requirements
pip install -r requirements.txt

echo ""
echo "Setup complete! Activate the environment with:"
echo "  source venv/bin/activate"
echo ""
echo "Then run the test script:"
echo "  python test_neutts.py"

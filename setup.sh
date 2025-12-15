#!/bin/bash
# Setup script for Face-Type project

echo "=========================================="
echo "Face-Type: Eye Tracking Gaze Typing Setup"
echo "=========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Found Python $python_version"
echo ""

# Create virtual environment (optional but recommended)
read -p "Create a virtual environment? (y/n) " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "Activating virtual environment..."
    source venv/bin/activate
    echo "Virtual environment activated!"
    echo ""
fi

# Install requirements
echo "Installing required packages..."
pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo ""
    echo "=========================================="
    echo "Installation completed successfully!"
    echo "=========================================="
    echo ""
    echo "To run the application:"
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "1. Activate virtual environment: source venv/bin/activate"
        echo "2. Run: python main.py"
    else
        echo "  python main.py"
    fi
    echo ""
    echo "Controls:"
    echo "  - Look at keys for 1.5 seconds to type"
    echo "  - Press 'c' to toggle camera view"
    echo "  - Press 'q' or ESC to quit"
    echo ""
else
    echo ""
    echo "Installation failed. Please check errors above."
    exit 1
fi


#!/bin/bash
# Quick run script for Face-Type

echo "🚀 Starting Face-Type..."
echo ""

# Check if dependencies are installed
if ! python3 -c "import cv2, mediapipe, numpy" 2>/dev/null; then
    echo "⚠️  Dependencies not found!"
    echo ""
    echo "Installing dependencies..."
    pip install -r requirements.txt
    
    if [ $? -ne 0 ]; then
        echo "❌ Failed to install dependencies"
        exit 1
    fi
    echo ""
fi

# Run the application
echo "👀 Launching Face-Type..."
echo "   - Look at keys for 1.5 seconds to type"
echo "   - Press 'c' to toggle camera"
echo "   - Press 'q' to quit"
echo ""
python3 main.py


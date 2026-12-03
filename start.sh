#!/bin/bash
# Quick start script for the control panel

echo "🎛️  Control Panel Setup"
echo "======================================"
echo ""

# Get the script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Check if we're in the right directory
if [ ! -f "$SCRIPT_DIR/controlpanel_app.py" ]; then
    echo "❌ Error: controlpanel_app.py not found"
    echo "Please run this script from the control_panel directory"
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "$SCRIPT_DIR/venv" ]; then
    echo "📦 Creating virtual environment..."
    if ! python3 -m venv "$SCRIPT_DIR/venv"; then
        echo "❌ Failed to create virtual environment"
        exit 1
    fi
    echo "✅ Virtual environment created"
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
if ! source "$SCRIPT_DIR/venv/bin/activate"; then
    echo "❌ Failed to activate virtual environment"
    exit 1
fi

# Install all declared dependencies, including additions to existing environments.
echo "📦 Installing dependencies..."
if ! python -m pip install -r "$SCRIPT_DIR/requirements.txt"; then
    echo "❌ Failed to install dependencies"
    exit 1
fi
echo "✅ Dependencies installed successfully"

echo ""
echo "======================================"
echo "🚀 Starting Control Panel..."
echo "======================================"
echo ""
echo "The control panel will be available at:"
echo "👉 http://localhost:8060"
echo ""
echo "Press Ctrl+C to stop"
echo ""

# Start the app
python "$SCRIPT_DIR/controlpanel_app.py"

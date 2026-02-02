#!/bin/bash
# Simple run script using UV

# Check if uv is installed
if ! command -v uv &> /dev/null; then
    echo "Error: uv is not installed. Please install it first:"
    echo "curl -LsSf https://astral.sh/uv/install.sh | sh"
    exit 1
fi

# Install dependencies if needed
if [ ! -d ".venv" ]; then
    echo "Setting up virtual environment..."
    uv venv
fi

# Activate virtual environment and install dependencies
echo "Installing dependencies..."
uv pip install -e .

# Make scheduler.py executable
chmod +x scheduler.py

# If parameters provided, run scheduler with them
if [ $# -gt 0 ]; then
    echo "Running scheduler with parameters: $@"
    uv run python scheduler.py "$@"
    exit $?
fi

echo "Setup complete! You can now use the scheduler:"
echo "  ./run.sh \"echo hello\" \"in 5 min\""
echo "  ./scheduler.py \"echo hello\" \"in 5 min\""
echo "  echo \"ls -la\" | ./scheduler.py 5pm"
echo ""
echo "Or run with uv:"
echo "  uv run python scheduler.py \"echo hello\" \"in 5 min\""
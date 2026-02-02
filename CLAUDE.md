# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a simple Python CLI tool for scheduling shell commands to run at specific times. The scheduler accepts human-readable time expressions (like "5pm", "in 5 min", "tomorrow 9am") and executes commands accordingly.

## Key Components

- `scheduler.py` - Main CLI application with argument parsing, time parsing, and command execution
- `pyproject.toml` - Python project configuration using modern packaging standards
- `run.sh` - Setup and execution script using uv package manager
- `demo.sh` - Demonstration script showing various usage patterns

## Development Commands

### Setup and Run
```bash
# Setup virtual environment and dependencies
./run.sh

# Run scheduler directly with parameters
./run.sh "echo hello" "in 5 min"

# Run using uv directly
uv run python scheduler.py "command" "time"

# Make scheduler executable and run directly
chmod +x scheduler.py
./scheduler.py "command" "time"
```

### Testing
```bash
# Run demo to test functionality
./demo.sh
```

## Architecture Notes

### Time Parsing Logic
The core scheduling logic in `parse_time_expression()` uses the `dateparser` library with custom handling for:
- Relative times starting with "in " (e.g., "in 5 min")
- Past times automatically shifted to tomorrow for time-only expressions
- Various date/time formats through dateparser's flexible parsing

### Command Execution
- Commands are executed in a separate thread to allow graceful cancellation
- Uses `subprocess.run()` with shell=True for maximum flexibility
- Handles both stdout and stderr output
- Signal handler for Ctrl+C cancellation

### Input Methods
Supports two input patterns:
1. Command line arguments: `scheduler.py "command" "time"`
2. Piped input: `echo "command" | scheduler.py "time"`

## Dependencies

- `dateparser>=1.1.0` - For flexible human-readable time parsing
- Python 3.8+ required
- Uses `uv` as the preferred package manager

## Package Configuration

The project uses modern Python packaging with `pyproject.toml`:
- Entry point script: `scheduler = "scheduler:main"`
- MIT license
- Hatchling build backend
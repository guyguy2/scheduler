#!/bin/bash
# Demo script to show scheduler functionality

echo "=== CLI Scheduler Demo ==="
echo "Current time: $(date)"
echo

echo "1. Testing direct command scheduling..."
.venv/bin/python scheduler.py "echo 'Hello from scheduler!'" "in 2 seconds"
echo

echo "2. Testing pipe input..."
echo "date +%T" | .venv/bin/python scheduler.py "in 3 seconds"
echo

echo "3. Testing longer delay (cancelling after 2 seconds)..."
timeout 2s .venv/bin/python scheduler.py "echo 'This should be cancelled'" "in 10 seconds" || echo "Cancelled as expected"
echo

echo "4. Testing help..."
.venv/bin/python scheduler.py --help
echo

echo "=== Demo complete ==="
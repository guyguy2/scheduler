#!/usr/bin/env python3
"""
Simple CLI scheduler tool - runs commands at specified times.

Usage:
  echo "command" | scheduler.py <time>
  scheduler.py "<command>" <time>
  
Time examples:
  - 5pm, 17:00, 10:30am
  - in 5 min, in 2 hours
  - 2026-06-30 10am
  - tomorrow 9am
"""

import sys
import time
import subprocess
import argparse
from datetime import datetime, timedelta
from typing import Optional, List
import threading
import signal

try:
    import dateparser
except ImportError:
    print("Error: dateparser not installed. Run: pip install dateparser", file=sys.stderr)
    sys.exit(1)


def parse_time_expression(time_str: str) -> Optional[datetime]:
    """Parse human-readable time expression into datetime object."""
    now = datetime.now()
    
    # Handle relative time patterns with 'in'
    if time_str.lower().startswith('in '):
        # Parse relative time directly
        parsed = dateparser.parse(time_str, settings={'RELATIVE_BASE': now})
        if parsed:
            return parsed
    
    # Use dateparser for general parsing
    parsed = dateparser.parse(time_str, settings={'RELATIVE_BASE': now})
    
    if parsed:
        # If parsed time is in the past and no date was specified, assume tomorrow
        if parsed < now and not any(word in time_str.lower() for word in ['tomorrow', 'next', '202', '201', 'in ']):
            # Check if it's just a time (like "5pm") without date
            if ':' in time_str or 'am' in time_str.lower() or 'pm' in time_str.lower():
                parsed = parsed + timedelta(days=1)
        
        return parsed
    
    return None


def format_schedule_time(dt: datetime) -> str:
    """Format datetime for user confirmation."""
    now = datetime.now()
    if dt.date() == now.date():
        return f"today at {dt.strftime('%I:%M %p')}"
    elif dt.date() == (now + timedelta(days=1)).date():
        return f"tomorrow at {dt.strftime('%I:%M %p')}"
    else:
        return dt.strftime('%Y-%m-%d at %I:%M %p')


def execute_command(command: str) -> None:
    """Execute the scheduled command."""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.stdout:
            print(result.stdout, end='')
        if result.stderr:
            print(result.stderr, end='', file=sys.stderr)
    except Exception as e:
        print(f"Error executing command: {e}", file=sys.stderr)


def schedule_command(command: str, target_time: datetime) -> None:
    """Schedule a command to run at the specified time."""
    now = datetime.now()
    delay = (target_time - now).total_seconds()
    
    if delay <= 0:
        print(f"Error: Scheduled time {format_schedule_time(target_time)} is in the past", file=sys.stderr)
        sys.exit(1)
    
    print(f"Scheduled '{command}' for {format_schedule_time(target_time)}")
    
    # Format delay in human-readable format
    hours = int(delay // 3600)
    minutes = int((delay % 3600) // 60)
    seconds = int(delay % 60)
    
    if hours > 0:
        print(f"Waiting {delay:.0f} seconds ({hours}h {minutes}m {seconds}s)...")
    elif minutes > 0:
        print(f"Waiting {delay:.0f} seconds ({minutes}m {seconds}s)...")
    else:
        print(f"Waiting {delay:.0f} seconds...")
    
    def run_after_delay():
        time.sleep(delay)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"\n[{timestamp}] Executing: {command}")
        execute_command(command)
    
    # Handle Ctrl+C gracefully
    def signal_handler(sig, frame):
        print("\nScheduler cancelled by user")
        sys.exit(0)
    
    signal.signal(signal.SIGINT, signal_handler)
    
    # Run in a separate thread to allow for cancellation
    thread = threading.Thread(target=run_after_delay)
    thread.daemon = True
    thread.start()
    thread.join()


def main():
    parser = argparse.ArgumentParser(
        description="Schedule commands to run at specific times",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  echo "echo hello" | scheduler.py 5pm
  scheduler.py "ls -la" "in 5 min"
  scheduler.py "echo 'Good morning'" "tomorrow 9am"
  scheduler.py "backup.sh" "2026-06-30 10am"
        """
    )
    
    parser.add_argument('command', nargs='?', help='Command to run (or read from stdin)')
    parser.add_argument('time', nargs='?', help='When to run the command (e.g., "5pm", "in 5 min", "tomorrow 9am")')
    
    args = parser.parse_args()
    
    # Handle default case when no arguments provided
    if not args.command and not args.time:
        command = 'echo "hello"'
        time_str = "in 2 seconds"
    else:
        # Get command from argument or stdin
        if args.command:
            command = args.command
        else:
            if sys.stdin.isatty():
                print("Error: No command provided. Use either:", file=sys.stderr)
                print("  scheduler.py \"<command>\" <time>", file=sys.stderr)
                print("  echo \"<command>\" | scheduler.py <time>", file=sys.stderr)
                sys.exit(1)
            command = sys.stdin.read().strip()
        
        if not command:
            print("Error: Empty command provided", file=sys.stderr)
            sys.exit(1)
        
        # Get time expression
        if not args.time:
            print("Error: No time expression provided", file=sys.stderr)
            sys.exit(1)
        time_str = args.time
    
    # Parse the time expression
    target_time = parse_time_expression(time_str)
    if not target_time:
        print(f"Error: Could not parse time expression '{time_str}'", file=sys.stderr)
        print("Try formats like: 5pm, in 5 min, tomorrow 9am, 2025-06-30 10am", file=sys.stderr)
        sys.exit(1)
    
    # Schedule and execute
    schedule_command(command, target_time)


if __name__ == "__main__":
    main()
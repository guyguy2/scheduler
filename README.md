# Scheduler

A simple Python CLI tool for scheduling shell commands to run at specific times using human-readable time expressions.

## Features

- Human-readable time expressions: `5pm`, `in 5 min`, `tomorrow 9am`
- Flexible date parsing via [dateparser](https://dateparser.readthedocs.io/)
- Piped input support for command chaining
- Graceful cancellation with Ctrl+C

## Installation

Requires Python 3.8+ and [uv](https://github.com/astral-sh/uv) package manager.

```bash
# Clone and setup
git clone https://github.com/guyguy2/scheduler.git
cd scheduler
./run.sh
```

## Usage

```bash
# Run a command at a specific time
./run.sh "echo hello" "5pm"
./run.sh "python backup.py" "in 30 min"
./run.sh "notify-send 'Meeting!'" "tomorrow 9am"

# Using uv directly
uv run python scheduler.py "command" "time"

# Piped input
echo "curl https://api.example.com" | ./run.sh "in 1 hour"
```

## Examples

```bash
# Relative times
./run.sh "echo done" "in 5 min"
./run.sh "echo done" "in 2 hours"

# Absolute times
./run.sh "echo done" "5pm"
./run.sh "echo done" "17:30"
./run.sh "echo done" "tomorrow 9am"
./run.sh "echo done" "next monday 10am"
```

## License

MIT

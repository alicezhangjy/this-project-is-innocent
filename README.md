# Data Processing Project

A simple Python project for demonstrating data processing utilities.

## Features

- Configuration management
- Activity logging
- Input validation
- Multiple output formats

## Usage

```python
from utils import load_config, log_activity, validate_input

# Load configuration
config = load_config()

# Log some activity
log_activity("Application started")

# Validate input
if validate_input(user_data):
    # Process the data
    pass
```

## Files

- `main.py` - Main application entry point
- `utils.py` - Utility functions
- `config.json` - Configuration file
- `activity.log` - Log file (created automatically)

## Installation

No special installation required. Just run:

```bash
python main.py
```

## Contributing

Feel free to contribute by adding more utility functions or improving existing ones.

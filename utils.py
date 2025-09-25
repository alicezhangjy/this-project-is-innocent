# Utility functions for data processing
import json
import os
from datetime import datetime

def load_config(config_file="config.json"):
    """
    Load configuration from a JSON file
    """
    try:
        with open(config_file, 'r') as f:
            config = json.load(f)
        return config
    except FileNotFoundError:
        print(f"Config file {config_file} not found, using defaults")
        return {"debug": True, "max_items": 100}

def log_activity(message, log_file="activity.log"):
    """
    Log activity with timestamp
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] {message}\n"
    
    with open(log_file, 'a') as f:
        f.write(log_entry)

def validate_input(data):
    """
    Simple input validation
    """
    if not data:
        return False
    
    if isinstance(data, str) and len(data.strip()) == 0:
        return False
    
    return True

def format_output(data, format_type="json"):
    """
    Format output data
    """
    if format_type == "json":
        return json.dumps(data, indent=2)
    elif format_type == "csv":
        if isinstance(data, list):
            return "\n".join([str(item) for item in data])
    
    return str(data)

# TODO: Add more utility functions as needed
# TODO: Implement error handling improvements
# TODO: Add unit tests for all functions

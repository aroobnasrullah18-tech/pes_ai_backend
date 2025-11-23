# utils.py

import datetime

def log_action(action: str, details: str):
    """Format a log entry for activity_logs table."""
    return {
        "action": action,
        "details": details,
        "created_at": datetime.datetime.utcnow().isoformat()
    }

def format_task(title: str, description: str, assigned_to: str = None):
    """Create a task dictionary for Supabase insert."""
    return {
        "title": title,
        "description": description,
        "status": "pending",
        "assigned_to": assigned_to,
        "created_at": datetime.datetime.utcnow().isoformat()
    }

def clean_message(message: str):
    """Trim and sanitize user input."""
    return message.strip().replace("\n", " ").replace("\r", "")
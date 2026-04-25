import json
import os

import sys

def get_app_data_dir():
    """Get the standard directory for user data on Windows"""
    app_name = "Reader3T_PDF"
    if os.name == 'nt':
        base = os.environ.get('APPDATA', os.path.expanduser('~'))
    else:
        base = os.path.expanduser('~')
    
    path = os.path.join(base, app_name)
    if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)
    return path

RECENT_FILE = os.path.join(get_app_data_dir(), "recent_files.json")
MAX_RECENT = 5

def load_recent() -> list:
    if os.path.exists(RECENT_FILE):
        try:
            with open(RECENT_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            return data if isinstance(data, list) else []
        except Exception:
            return []
    return []

def save_recent(path: str):
    recent = load_recent()
    if path in recent:
        recent.remove(path)
    recent.insert(0, path)
    with open(RECENT_FILE, "w", encoding="utf-8") as f:
        json.dump(recent[:MAX_RECENT], f, ensure_ascii=False)

def clear_recent():
    with open(RECENT_FILE, "w", encoding="utf-8") as f:
        json.dump([], f)
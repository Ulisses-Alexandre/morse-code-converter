"""
Settings manager module.

This module saves and loads user preferences using a JSON settings file.
"""

import json
from pathlib import Path


SETTINGS_FILE = Path("settings.json")


DEFAULT_SETTINGS = {
    "dark_mode": False,
    "language": "en",
    "dot_duration_ms": 150,
    "frequency_hz": 700,
    "volume_percent": 70,
    "preserve_international": False,
}


def load_settings():
    """
    Load settings from settings.json.

    If the file does not exist or contains invalid data, default settings are used.
    """
    if not SETTINGS_FILE.exists():
        save_settings(DEFAULT_SETTINGS)
        return DEFAULT_SETTINGS.copy()

    try:
        with open(SETTINGS_FILE, "r", encoding="utf-8") as file:
            loaded_settings = json.load(file)
    except (json.JSONDecodeError, OSError):
        save_settings(DEFAULT_SETTINGS)
        return DEFAULT_SETTINGS.copy()

    settings = DEFAULT_SETTINGS.copy()
    settings.update(loaded_settings)

    return settings


def save_settings(settings):
    """
    Save settings to settings.json.
    """
    complete_settings = DEFAULT_SETTINGS.copy()
    complete_settings.update(settings)

    with open(SETTINGS_FILE, "w", encoding="utf-8") as file:
        json.dump(complete_settings, file, indent=4, ensure_ascii=False)


def update_setting(key, value):
    """
    Update one setting and save the settings file.
    """
    settings = load_settings()
    settings[key] = value
    save_settings(settings)
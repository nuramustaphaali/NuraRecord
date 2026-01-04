import json
import os
import logging

SETTINGS_FILE = 'settings.json'

DEFAULT_CONFIG = {
    "save_directory": os.path.join(os.path.expanduser("~"), "Desktop", "NuraRecord_Shots"),
    "hotkey": "ctrl+shift+s",
    "sound_enabled": True,
    "notification_enabled": True
}

class ConfigManager:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.config = DEFAULT_CONFIG.copy()
        self.load_settings()

    def load_settings(self):
        """Loads settings from JSON, or creates default if missing."""
        if not os.path.exists(SETTINGS_FILE):
            self.logger.info("No settings file found. Creating default.")
            self.save_settings()
            return

        try:
            with open(SETTINGS_FILE, 'r') as f:
                data = json.load(f)
                # Update default with loaded data (preserves new keys if we add them later)
                self.config.update(data)
                self.logger.info("Settings loaded successfully.")
        except Exception as e:
            self.logger.error(f"Settings file corrupted: {e}. Using defaults.")
            self.save_settings() # Reset to clean state

    def save_settings(self):
        """Saves current config to JSON."""
        try:
            with open(SETTINGS_FILE, 'w') as f:
                json.dump(self.config, f, indent=4)
        except Exception as e:
            self.logger.error(f"Could not save settings: {e}")

    def get(self, key):
        return self.config.get(key, DEFAULT_CONFIG.get(key))
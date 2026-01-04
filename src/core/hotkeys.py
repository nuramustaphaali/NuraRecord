import keyboard
import logging
import time

class HotkeyManager:
    def __init__(self, capture_callback, hotkey_combo):
        self.logger = logging.getLogger(__name__)
        self.capture_callback = capture_callback
        self.hotkey = hotkey_combo # Loaded from config

    def start(self):
        try:
            keyboard.add_hotkey(self.hotkey, self._on_trigger)
            self.logger.info(f"Listening for: {self.hotkey}")
        except Exception as e:
            self.logger.error(f"Invalid hotkey '{self.hotkey}': {e}")

    def stop(self):
        keyboard.unhook_all()

    def _on_trigger(self):
        time.sleep(0.1)
        self.capture_callback()
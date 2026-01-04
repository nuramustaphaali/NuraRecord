import winsound
import logging

class UserFeedback:
    def __init__(self, tray_icon=None):
        self.tray_icon = tray_icon
        self.logger = logging.getLogger(__name__)

    # --- SOUNDS ---
    def play_shutter_sound(self):
        """Camera Click"""
        try:
            winsound.PlaySound("SystemAsterisk", winsound.SND_ALIAS | winsound.SND_ASYNC)
        except: pass

    def play_rec_start(self):
        """High-Pitch Double Beep"""
        try:
            winsound.Beep(1000, 150)
            winsound.Beep(1500, 200)
        except: pass

    def play_rec_stop(self):
        """Low-Pitch Beep"""
        try:
            winsound.Beep(500, 400)
        except: pass

    def play_state_change(self):
        """Short Blip"""
        try:
            winsound.Beep(800, 100)
        except: pass

    # --- NOTIFICATIONS ---
    def show_notification(self, title, message):
        if self.tray_icon:
            try:
                self.tray_icon.notify(message, title)
            except Exception as e:
                self.logger.error(f"Notification failed: {e}")

    def update_icon_ref(self, icon):
        self.tray_icon = icon
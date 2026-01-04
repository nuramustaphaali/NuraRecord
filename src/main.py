import sys
import os
import logging
import threading
import time
import traceback # <-- NEW: For detailed crash reports

sys.path.append(os.path.join(os.path.dirname(__file__)))

from utils.logger import setup_logger
from utils.config import ConfigManager
from utils.feedback import UserFeedback
from core.capture import ScreenCapture
from core.storage import ImageStorage
from core.hotkeys import HotkeyManager
from core.recorder import ScreenRecorder
from ui.tray import SystemTrayApp
from ui.snipper import ScreenSnipper
from ui.effects import VisualEffects
from ui.hud import RecordingHUD

# Global State
engine = None
storage = None
recorder = None
feedback = None
config_mgr = None
hotkey_mgr = None
app_tray = None
effects = None
hud = None

# --- CRASH HANDLER (NEW) ---
def handle_exception(exc_type, exc_value, exc_traceback):
    """Catches any unhandled error and logs it before crashing."""
    if issubclass(exc_type, KeyboardInterrupt):
        sys.__excepthook__(exc_type, exc_value, exc_traceback)
        return

    logging.critical("Uncaught Exception", exc_info=(exc_type, exc_value, exc_traceback))
    
    # Optional: Show a popup box if it's a GUI app so user knows it died
    try:
        import ctypes
        ctypes.windll.user32.MessageBoxW(0, f"Critical Error:\n{exc_value}", "NuraRecord Crashed", 16)
    except:
        pass

sys.excepthook = handle_exception
# ---------------------------

def perform_capture():
    try:
        snipper_tool = ScreenSnipper()
        coords = snipper_tool.start_selection()
        
        if coords:
            time.sleep(0.3)
            img = engine.take_screenshot(enhance_sharpness=True, region=coords)
            if img:
                effects.show_flash()
                path = storage.save_image(img)
                if path:
                    if config_mgr.get("sound_enabled"): feedback.play_shutter_sound()
                    if config_mgr.get("notification_enabled"): 
                        feedback.show_notification("Captured!", "Screenshot saved.")
    except Exception as e:
        logging.error(f"Error during capture: {e}")
        feedback.show_notification("Error", "Screenshot failed. Check logs.")

def perform_record_start():
    global hud
    try:
        if recorder.is_recording: return

        snipper_tool = ScreenSnipper()
        coords = snipper_tool.start_selection()
        
        if coords:
            effects.show_countdown()
            recorder.start(region=coords)
            app_tray.set_icon_recording()
            if config_mgr.get("sound_enabled"): feedback.play_rec_start()

            hud = RecordingHUD(
                stop_callback=perform_record_stop,
                pause_callback=perform_record_pause,
                resume_callback=perform_record_resume
            )
            hud.show()
    except Exception as e:
        logging.error(f"Error starting record: {e}")

def perform_record_stop():
    global hud
    try:
        if recorder.is_recording:
            recorder.stop()
            if hud:
                hud.close()
                hud = None
            app_tray.set_icon_idle()
            if config_mgr.get("sound_enabled"): feedback.play_rec_stop()
            feedback.show_notification("Video Saved", "Recording saved.")
        else:
            if hud: hud.close()
    except Exception as e:
        logging.error(f"Error stopping record: {e}")

def perform_record_pause():
    if recorder.is_recording and not recorder.is_paused:
        recorder.pause()
        app_tray.set_icon_paused()
        feedback.play_state_change()

def perform_record_resume():
    if recorder.is_recording and recorder.is_paused:
        recorder.resume()
        app_tray.set_icon_recording()
        feedback.play_state_change()

def perform_open_folder():
    try: os.startfile(storage.base_dir)
    except: pass

def perform_exit():
    global hud
    if recorder.is_recording: recorder.stop()
    if hud: hud.close()
    if hotkey_mgr: hotkey_mgr.stop()
    logging.info("Cleanup complete.") 

def main():
    global engine, storage, recorder, feedback, config_mgr, hotkey_mgr, app_tray, effects
    
    setup_logger()
    logging.info("--- NuraRecord Launching ---")
    
    config_mgr = ConfigManager()
    
    save_path = config_mgr.get("save_directory")
    engine = ScreenCapture()
    storage = ImageStorage(save_dir=save_path)
    recorder = ScreenRecorder(storage_engine=storage)
    feedback = UserFeedback()
    effects = VisualEffects()

    hotkey_mgr = HotkeyManager(capture_callback=perform_capture, hotkey_combo=config_mgr.get("hotkey"))
    hotkey_mgr.start()
    
    app_tray = SystemTrayApp(
        capture_func=perform_capture,
        record_start_func=perform_record_start,
        record_stop_func=perform_record_stop,
        record_pause_func=perform_record_pause,
        record_resume_func=perform_record_resume,
        open_folder_func=perform_open_folder,
        exit_func=perform_exit,
        storage_engine=storage
    )
    
    app_tray.setup()
    feedback.update_icon_ref(app_tray.icon)
    
    logging.info("App Ready.")
    app_tray.run() 
    
    logging.info("--- NuraRecord Exited Cleanly ---")

if __name__ == "__main__":
    main()
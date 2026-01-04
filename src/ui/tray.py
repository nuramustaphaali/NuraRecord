import pystray
from pystray import MenuItem as item
from ui.icon_gen import create_default_icon, create_recording_icon, create_paused_icon
import logging
import os

class SystemTrayApp:
    def __init__(self, capture_func, record_start_func, record_stop_func, record_pause_func, record_resume_func, open_folder_func, exit_func, storage_engine):
        self.logger = logging.getLogger(__name__)
        self.capture_func = capture_func
        self.record_start_func = record_start_func
        self.record_stop_func = record_stop_func
        self.record_pause_func = record_pause_func
        self.record_resume_func = record_resume_func
        self.open_folder_func = open_folder_func
        self.exit_app_func = exit_func
        self.storage = storage_engine # Need access to storage for recent files
        self.icon = None

    def get_menu(self):
        """Generates the menu dynamically."""
        
        # 1. Standard Controls
        menu_items = [
            item('📸 Screenshot (Region)', self.on_capture),
            pystray.Menu.SEPARATOR,
            item('🔴 Start Recording', self.on_rec_start),
            item('⏸ Pause', self.on_rec_pause),
            item('▶ Resume', self.on_rec_resume),
            item('⬛ Stop', self.on_rec_stop),
            pystray.Menu.SEPARATOR
        ]

        # 2. Dynamic Recent Files
        if self.storage.recent_files:
            recents = []
            for path in self.storage.recent_files:
                name = os.path.basename(path)
                # Create a lambda that captures the current 'path' variable
                recents.append(item(f"📄 {name}", lambda i, p=path: self.open_file(p)))
            
            menu_items.append(item('Recent Files', pystray.Menu(lambda: recents)))
            menu_items.append(pystray.Menu.SEPARATOR)

        # 3. Footer
        menu_items.append(item('📂 Open Folder', self.on_open_folder))
        menu_items.append(item('❌ Exit', self.on_exit))

        return pystray.Menu(*menu_items)

    def setup(self):
        image = create_default_icon()
        # Pass the get_menu function itself, not the result
        # We must CALL the function with () so it returns the menu object
        self.icon = pystray.Icon("NuraRecord", image, "NuraRecord", menu=self.get_menu())

    # --- Actions ---
    def open_file(self, path):
        try: os.startfile(path)
        except: pass

    # --- Icon States ---
    def set_icon_idle(self):
        if self.icon: self.icon.icon = create_default_icon()
    def set_icon_recording(self):
        if self.icon: self.icon.icon = create_recording_icon()
    def set_icon_paused(self):
        if self.icon: self.icon.icon = create_paused_icon()

    # --- Callbacks ---
    def on_capture(self, icon, item): self.capture_func()
    def on_rec_start(self, icon, item): self.record_start_func()
    def on_rec_stop(self, icon, item): self.record_stop_func()
    def on_rec_pause(self, icon, item): self.record_pause_func()
    def on_rec_resume(self, icon, item): self.record_resume_func()
    def on_open_folder(self, icon, item): self.open_folder_func()
    def on_exit(self, icon, item):
        self.logger.info("User requested Exit.")
        self.exit_app_func() # Clean up resources first
        self.icon.stop()     # This breaks the main loop, closing the app
    
    def run(self):
        self.icon.run()
import os
from datetime import datetime
import logging
from collections import deque # Efficient list for keeping last N items

class ImageStorage:
    def __init__(self, save_dir):
        self.logger = logging.getLogger(__name__)
        self.base_dir = save_dir
        
        # Keep track of last 5 files
        self.recent_files = deque(maxlen=5) 
        self._ensure_directory()

    def _ensure_directory(self):
        try:
            os.makedirs(self.base_dir, exist_ok=True)
        except OSError:
            self.base_dir = os.path.join(os.getcwd(), "NuraRecord_Safe")
            os.makedirs(self.base_dir, exist_ok=True)

    def get_unique_filename(self, extension=".png"):
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        if extension == ".avi":
            base_name = f"NuraRecord_Video_{timestamp}"
        else:
            base_name = f"NuraRecord_{timestamp}"
            
        full_path = os.path.join(self.base_dir, base_name + extension)
        counter = 1
        while os.path.exists(full_path):
            full_path = os.path.join(self.base_dir, f"{base_name}_{counter}{extension}")
            counter += 1  
        return full_path

    def save_image(self, image):
        try:
            file_path = self.get_unique_filename(".png")
            image.save(file_path, "PNG", optimize=True)
            
            # ADD TO RECENT
            self.recent_files.appendleft(file_path)
            return file_path
        except Exception:
            return None

    def save_video_filename(self):
        """Generates filename for video and tracks it."""
        path = self.get_unique_filename(".avi")
        # We add it to recent NOW so it appears in menu immediately (or add later if you prefer)
        # Usually better to add after saving, but for filename generation we just return path
        return path

    def add_video_to_recent(self, path):
        """Manually add a video path to recent list after recording stops."""
        if os.path.exists(path):
            self.recent_files.appendleft(path)
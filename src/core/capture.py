from PIL import ImageGrab, ImageFilter
from utils.system import set_dpi_awareness
import logging
import time

class ScreenCapture:
    def __init__(self):
        set_dpi_awareness()
        self.logger = logging.getLogger(__name__)

    def take_screenshot(self, enhance_sharpness=True, region=None):
        """
        Captures the screen.
        region: (x1, y1, x2, y2) tuple to crop.
        """
        start_time = time.time()

        try:
            # 1. Capture Full Screen
            screenshot = ImageGrab.grab(all_screens=True)
            
            # 2. Crop if region provided
            if region:
                screenshot = screenshot.crop(region)

            # 3. Enhance
            if enhance_sharpness:
                screenshot = screenshot.filter(ImageFilter.SHARPEN)

            duration = time.time() - start_time
            self.logger.info(f"Capture processed in {duration:.4f} seconds")
            
            return screenshot

        except Exception as e:
            self.logger.error(f"Capture failed: {e}")
            return None
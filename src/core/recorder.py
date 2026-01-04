import cv2
import numpy as np
from PIL import ImageGrab
import threading
import time
import logging
import os

class ScreenRecorder:
    def __init__(self, storage_engine):
        self.logger = logging.getLogger(__name__)
        self.storage = storage_engine
        self.is_recording = False
        self.is_paused = False
        self.thread = None
        self.writer = None
        self.region = None 

    def start(self, region=None):
        if self.is_recording:
            return

        self.region = region
        self.is_recording = True
        self.is_paused = False
        
        self.thread = threading.Thread(target=self._record_loop)
        self.thread.start()
        self.logger.info("Recording started.")

    def stop(self):
        self.is_recording = False
        self.is_paused = False
        if self.thread:
            self.thread.join()
        self.logger.info("Recording stopped.")

    def pause(self):
        self.is_paused = True
        self.logger.info("Recording paused.")

    def resume(self):
        self.is_paused = False
        self.logger.info("Recording resumed.")

    def _record_loop(self):
        # 1. Setup Filename
        filepath = self.storage.get_unique_filename(".avi")
        self.logger.info(f"Writing video to: {filepath}")

        # 2. Setup Resolution
        if self.region:
            dummy = ImageGrab.grab(bbox=self.region, all_screens=True)
        else:
            dummy = ImageGrab.grab(all_screens=True)
        
        width, height = dummy.size
        
        # 3. Setup Video Writer
        fourcc = cv2.VideoWriter_fourcc(*'XVID')
        
        # We lower target FPS to 10.0 which is smoother for your PC
        target_fps = 10.0 
        frame_duration = 1.0 / target_fps
        
        self.writer = cv2.VideoWriter(filepath, fourcc, target_fps, (width, height))

        # 4. Smart Sync Loop
        last_frame = None
        
        # We start the clock before the loop
        last_time = time.time()
        accumulator = 0.0

        while self.is_recording:
            now = time.time()
            dt = now - last_time
            last_time = now
            
            # Handle Pause
            if self.is_paused:
                time.sleep(0.1)
                # Reset clock so we don't jump when resuming
                last_time = time.time() 
                continue

            # Add elapsed time to our "bucket"
            accumulator += dt

            # --- CAPTURE ---
            try:
                if self.region:
                    img = ImageGrab.grab(bbox=self.region, all_screens=True)
                else:
                    img = ImageGrab.grab(all_screens=True)

                frame = np.array(img)
                frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
                last_frame = frame
            except Exception as e:
                self.logger.error(f"Capture error: {e}")
                break

            # --- WRITE (Sync Logic) ---
            # If we have enough time in the bucket for 1 or more frames, write them.
            # If the computer was slow (accumulator is high), this loop runs twice
            # to duplicate the frame and keep the video sync.
            while accumulator >= frame_duration:
                if last_frame is not None:
                    self.writer.write(last_frame)
                accumulator -= frame_duration

            # Tiny sleep to prevent CPU 100% usage if we are actually fast
            time.sleep(0.001)

        # 5. Cleanup
        self.writer.release()
        self.storage.add_video_to_recent(filepath)
        self.logger.info("Video saved.")
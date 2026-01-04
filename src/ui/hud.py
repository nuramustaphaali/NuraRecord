import tkinter as tk
import time
import threading

class RecordingHUD:
    def __init__(self, stop_callback, pause_callback, resume_callback):
        self.root = None
        self.stop_callback = stop_callback
        self.pause_callback = pause_callback
        self.resume_callback = resume_callback
        self.is_paused = False
        self.start_time = 0
        self.elapsed_offset = 0 # To handle pause duration
        self.timer_running = False

    def show(self):
        """Creates and shows the HUD window."""
        # Run in a separate thread so it doesn't block the recorder
        self.thread = threading.Thread(target=self._build_ui)
        self.thread.daemon = True
        self.thread.start()

    def _build_ui(self):
        self.root = tk.Tk()
        
        # Window Settings: Frameless, Topmost, Bottom-Left
        self.root.overrideredirect(True) # No title bar
        self.root.attributes("-topmost", True)
        self.root.attributes("-alpha", 0.8) # Slight transparency
        self.root.configure(bg="#222222") # Dark Grey

        # Position: Bottom Left (x=20, y=ScreenHeight - 80)
        screen_h = self.root.winfo_screenheight()
        self.root.geometry(f"200x50+20+{screen_h - 100}")

        # --- UI ELEMENTS ---
        
        # 1. Timer Label
        self.lbl_timer = tk.Label(self.root, text="00:00", font=("Consolas", 14, "bold"), fg="white", bg="#222222")
        self.lbl_timer.pack(side="left", padx=10)

        # 2. Pause/Resume Button
        self.btn_pause = tk.Button(self.root, text="⏸", command=self.toggle_pause, 
                                   bg="#444444", fg="white", bd=0, width=3, cursor="hand2")
        self.btn_pause.pack(side="left", padx=2)

        # 3. Stop Button
        self.btn_stop = tk.Button(self.root, text="⏹", command=self.on_stop, 
                                  bg="#cc0000", fg="white", bd=0, width=3, cursor="hand2")
        self.btn_stop.pack(side="left", padx=2)

        # Start Timer Logic
        self.start_time = time.time()
        self.timer_running = True
        self._update_timer()

        self.root.mainloop()

    def _update_timer(self):
        if not self.root: return
        
        if self.timer_running and not self.is_paused:
            # Calculate elapsed time
            elapsed = time.time() - self.start_time
            mins, secs = divmod(int(elapsed), 60)
            time_str = f"{mins:02}:{secs:02}"
            
            try:
                self.lbl_timer.config(text=time_str)
            except:
                return # Window closed

        # Schedule next update in 1 second
        if self.root:
            self.root.after(1000, self._update_timer)

    def toggle_pause(self):
        if self.is_paused:
            # RESUME
            self.is_paused = False
            self.btn_pause.config(text="⏸", bg="#444444") # Reset color
            # Adjust start_time so timer doesn't jump
            self.start_time = time.time() - self.elapsed_last_pause
            self.resume_callback()
        else:
            # PAUSE
            self.is_paused = True
            self.btn_pause.config(text="▶", bg="#d4af37") # Gold color
            self.elapsed_last_pause = time.time() - self.start_time
            self.pause_callback()

    def on_stop(self):
        self.timer_running = False
        self.stop_callback() # Call the main app stop
        self.close()

    def close(self):
        """Safely closes the HUD window."""
        if self.root:
            try:
                self.root.quit() # Stop mainloop
                self.root.destroy() # Destroy window
            except:
                pass
            self.root = None
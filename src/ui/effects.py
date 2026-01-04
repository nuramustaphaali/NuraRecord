import tkinter as tk
import time
import threading

class VisualEffects:
    def show_flash(self):
        """Creates a quick white flash on the screen."""
        def _flash():
            root = tk.Tk()
            root.attributes("-fullscreen", True)
            root.attributes("-alpha", 0.4) # Semi-transparent
            root.attributes("-topmost", True)
            root.configure(background='white')
            
            # Close after 100ms
            root.after(100, root.destroy)
            root.mainloop()
            
        threading.Thread(target=_flash).start()

    def show_countdown(self):
        """Shows 3... 2... 1... overlay. Blocks until finished."""
        # We run this on the main thread usually, or block until done
        root = tk.Tk()
        root.attributes("-fullscreen", True)
        root.attributes("-alpha", 0.5) # Dark background
        root.attributes("-topmost", True)
        root.configure(background='black')
        
        label = tk.Label(root, text="3", font=("Arial", 100, "bold"), fg="white", bg="black")
        label.pack(expand=True)

        def count(n):
            if n > 0:
                label.config(text=str(n))
                # Schedule next count
                root.after(1000, count, n-1)
            else:
                root.destroy()

        # Start countdown
        root.after(100, count, 3)
        root.mainloop()
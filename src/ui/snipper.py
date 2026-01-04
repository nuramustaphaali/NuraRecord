import tkinter as tk
from ctypes import windll

class ScreenSnipper:
    def __init__(self):
        self.root = None
        self.start_x = None
        self.start_y = None
        self.cur_x = None
        self.cur_y = None
        self.rect = None
        self.selection = None

    def start_selection(self):
        self.selection = None
        
        self.root = tk.Tk()
        self.root.attributes("-fullscreen", True)
        self.root.attributes("-alpha", 0.3)
        self.root.attributes("-topmost", True)
        self.root.configure(background='black')
        
        self.canvas = tk.Canvas(self.root, cursor="cross", bg="black", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        self.canvas.bind("<Escape>", self.on_cancel)

        self.root.focus_force()
        self.root.mainloop()
        
        return self.selection

    def on_press(self, event):
        self.start_x = event.x
        self.start_y = event.y
        
        # FIX: Initialize current position immediately to avoid 'NoneType' error
        self.cur_x = event.x
        self.cur_y = event.y
        
        self.rect = self.canvas.create_rectangle(
            self.start_x, self.start_y, 1, 1, 
            outline='white', width=4
        )

    def on_drag(self, event):
        self.cur_x, self.cur_y = (event.x, event.y)
        self.canvas.coords(self.rect, self.start_x, self.start_y, self.cur_x, self.cur_y)

    def on_release(self, event):
        # Safety check: if user didn't move mouse, cur_x might still be None in old code.
        # But now it is safe because we set it in on_press.
        if self.cur_x is None or self.cur_y is None:
            self.cur_x = self.start_x
            self.cur_y = self.start_y

        x1 = min(self.start_x, self.cur_x)
        y1 = min(self.start_y, self.cur_y)
        x2 = max(self.start_x, self.cur_x)
        y2 = max(self.start_y, self.cur_y)

        # Force Integers
        x1, y1 = int(x1), int(y1)
        x2, y2 = int(x2), int(y2)

        if (x2 - x1) > 5 and (y2 - y1) > 5:
            self.selection = (x1, y1, x2, y2)
        
        self.close()

    def on_cancel(self, event):
        self.selection = None
        self.close()

    def close(self):
        if self.root:
            self.root.destroy()
            self.root = None
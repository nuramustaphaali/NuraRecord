import ctypes
from ctypes import windll

def set_dpi_awareness():
    """
    Forces the process to be DPI aware.
    Must be called before taking any screenshots.
    """
    try:
        windll.shcore.SetProcessDpiAwareness(2) # Per-Monitor v2
    except Exception:
        try:
            windll.user32.SetProcessDPIAware() # Fallback
        except Exception:
            pass # Fail silently, we tried our best

def get_real_resolution():
    """Returns the (width, height) of the primary screen in physical pixels."""
    user32 = windll.user32
    hdc = user32.GetDC(0)
    width = windll.gdi32.GetDeviceCaps(hdc, 8)  # HORZRES
    height = windll.gdi32.GetDeviceCaps(hdc, 10) # VERTRES
    user32.ReleaseDC(0, hdc)
    return width, height
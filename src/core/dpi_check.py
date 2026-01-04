import ctypes
from ctypes import windll

def set_dpi_awareness():
    """
    Forces the process to be DPI aware.
    This prevents Windows from scaling our app, allowing us to see real pixels.
    """
    try:
        # Try to set Per-Monitor DPI Awareness (Windows 8.1+)
        # PROCESS_PER_MONITOR_DPI_AWARE = 2
        windll.shcore.SetProcessDpiAwareness(2)
        print("[SUCCESS] DPI Awareness set to: Per-Monitor (v2)")
    except Exception:
        try:
            # Fallback for older Windows 10 versions or Windows 8
            windll.user32.SetProcessDPIAware()
            print("[SUCCESS] DPI Awareness set to: System Aware (Legacy)")
        except Exception as e:
            print(f"[ERROR] Could not set DPI awareness: {e}")

def get_screen_metrics():
    """
    Compares 'Logical' size (what Windows wants us to see) 
    vs 'Physical' size (what the hardware actually is).
    """
    user32 = windll.user32
    
    # 1. Get Logical Metrics (Standard System Metrics)
    # SM_CXSCREEN = 0, SM_CYSCREEN = 1
    logical_width = user32.GetSystemMetrics(0)
    logical_height = user32.GetSystemMetrics(1)
    
    # 2. Get Physical Metrics (Real Hardware Resolution)
    # GetDC(0) retrieves the context for the entire screen
    hdc = user32.GetDC(0)
    
    # HORZRES = 8, VERTRES = 10 (Indices for real resolution)
    physical_width = windll.gdi32.GetDeviceCaps(hdc, 8)
    physical_height = windll.gdi32.GetDeviceCaps(hdc, 10)
    
    # Release the context
    user32.ReleaseDC(0, hdc)
    
    return (logical_width, logical_height), (physical_width, physical_height)

if __name__ == "__main__":
    print("--- NuraRecord DPI Analysis ---")
    
    # Step 1: Check without fixing DPI
    print("\n[Test 1] Before setting DPI Awareness:")
    l, p = get_screen_metrics()
    print(f"   Windows Reports: {l[0]}x{l[1]}")
    print(f"   Real Hardware:   {p[0]}x{p[1]}")
    
    if l != p:
        print("   ⚠️  WARNING: Scaling is ACTIVE. Standard screenshots will be BLURRY.")
    else:
        print("   ℹ️  Note: Scaling is 100% or Windows is lying.")

    # Step 2: Fix DPI Awareness
    print("\n[Test 2] Setting DPI Awareness...")
    set_dpi_awareness()
    
    # Step 3: Check again
    l_new, p_new = get_screen_metrics()
    print(f"   Windows Reports: {l_new[0]}x{l_new[1]}")
    print(f"   Real Hardware:   {p_new[0]}x{p_new[1]}")
    
    # Calculation
    scale_factor = p_new[0] / l[0]
    print(f"\n--- CONCLUSION ---")
    print(f"Detected Scale Factor: {scale_factor:.2f}x (approx {int(scale_factor*100)}%)")
    print(f"Target Capture Resolution: {p_new[0]}x{p_new[1]}")
import sys
import os
import time

# FIX: Add 'src' to the Python path so imports work correctly
# This allows 'from utils import...' to work inside the capture engine
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

# Now we import directly (as if we were inside src)
from utils.logger import setup_logger
from core.capture import ScreenCapture
from core.storage import ImageStorage

def run_stress_test():
    setup_logger()
    print("--- Phase 11: Stress Test ---")
    
    try:
        engine = ScreenCapture()
        # Save to a temp folder so we don't mess up your Desktop
        storage = ImageStorage(save_dir=os.path.join(os.getcwd(), "StressTest_Output"))

        print("WARNING: Taking 10 screenshots in rapid succession...")
        time.sleep(1)

        start_total = time.time()
        
        for i in range(10):
            print(f"   [Shot {i+1}/10] Capturing...")
            
            # We simulate a "Full Screen" capture (heaviest workload)
            img = engine.take_screenshot(enhance_sharpness=True)
            
            if img:
                storage.save_image(img)
            else:
                print("   [FAIL] Capture returned None")

        end_total = time.time()
        total_time = end_total - start_total
        avg_time = total_time / 10

        print("\n--- RESULTS ---")
        print(f"Total Time:   {total_time:.2f} seconds")
        print(f"Average/Shot: {avg_time:.4f} seconds")
        print("----------------")
        
        if avg_time < 1.0:
            print("✅ PERFORMANCE: EXCELLENT (< 1.0s)")
        elif avg_time < 2.0:
            print("⚠️ PERFORMANCE: OKAY (1.0s - 2.0s)")
        else:
            print("❌ PERFORMANCE: SLOW (> 2.0s)")

    except Exception as e:
        print(f"CRITICAL ERROR during test: {e}")

if __name__ == "__main__":
    run_stress_test()
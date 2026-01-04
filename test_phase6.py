import os
import sys
from PIL import Image

sys.path.append(os.path.join(os.path.dirname(__file__)))

from src.utils.logger import setup_logger
from src.core.storage import ImageStorage

def run_test():
    setup_logger()
    print("--- Phase 6: Storage Robustness Test ---")

    # 1. Initialize
    storage = ImageStorage()
    print(f"Target Directory: {storage.base_dir}")

    # 2. Simulate Burst (Saving 3 images instantly)
    print("\nSimulating 'Burst Mode' (3 saves in <1 second)...")
    
    # Create a tiny 10x10 black square to use as a dummy image
    dummy_img = Image.new('RGB', (10, 10), color = 'black')

    paths = []
    for i in range(3):
        path = storage.save_image(dummy_img)
        paths.append(path)
        print(f"   Saved #{i+1}: {os.path.basename(path)}")

    # 3. Validation
    if len(set(paths)) == 3:
        print("\n[SUCCESS] All files saved with unique names.")
        print("Check your 'Pictures/NuraRecord' folder to confirm.")
    else:
        print("\n[FAIL] Duplicate filenames detected!")

if __name__ == "__main__":
    run_test()
import os
import sys
import importlib

def check_dependencies():
    required = ['PIL', 'cv2', 'numpy', 'pystray', 'keyboard', 'winsound']
    missing = []
    
    print(f"Checking {len(required)} dependencies...")
    for lib in required:
        try:
            if lib == 'PIL': importlib.import_module('PIL')
            elif lib == 'cv2': importlib.import_module('cv2')
            elif lib == 'numpy': importlib.import_module('numpy')
            elif lib == 'pystray': importlib.import_module('pystray')
            elif lib == 'keyboard': importlib.import_module('keyboard')
            elif lib == 'winsound': import winsound
            print(f"  [OK] {lib}")
        except ImportError:
            print(f"  [FAIL] {lib} is missing!")
            missing.append(lib)
            
    return missing

def check_permissions():
    print("\nChecking File Permissions...")
    # Check Logs
    log_dir = os.path.join(os.getcwd(), 'logs')
    try:
        os.makedirs(log_dir, exist_ok=True)
        test_file = os.path.join(log_dir, 'permission_test.txt')
        with open(test_file, 'w') as f: f.write("ok")
        os.remove(test_file)
        print("  [OK] Log Directory (Write Access)")
    except Exception as e:
        print(f"  [FAIL] Log Directory: {e}")

    # Check Desktop Access
    desktop = os.path.join(os.path.expanduser("~"), "Desktop")
    if os.path.exists(desktop):
        print("  [OK] Desktop Found")
    else:
        print("  [WARNING] Desktop folder not found (OneDrive issue?)")

def main():
    print("--- NuraRecord Health Check ---")
    print(f"Python Version: {sys.version.split()[0]}")
    
    missing = check_dependencies()
    check_permissions()
    
    print("\n--- DIAGNOSIS ---")
    if missing:
        print("❌ CRITICAL: Missing libraries.")
        print(f"Run: pip install {' '.join(missing)}")
    else:
        print("✅ SYSTEM HEALTHY. App should run correctly.")

if __name__ == "__main__":
    main()
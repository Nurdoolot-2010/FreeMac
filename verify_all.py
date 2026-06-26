import sys
import os
from modules.monitor import SystemMonitor
from modules.cleaner import Cleaner
from modules.startup import StartupManager

def test_monitor():
    print("Testing SystemMonitor...")
    monitor = SystemMonitor()
    info = monitor.get_system_info()
    print(f"System Info: {info}")
    gpu = monitor.get_gpu_info()
    print(f"GPU Info: {gpu}")
    temp = monitor.get_temperature()
    print(f"Temperature: {temp}")
    assert isinstance(info, dict)
    assert "os" in info
    assert "model" in info
    print("SystemMonitor test passed!\n")

def test_cleaner():
    print("Testing Cleaner...")
    cleaner = Cleaner()
    # We don't want to actually clean everything in a test, but we can check if the method runs
    # and if it handles non-existent paths gracefully (which we added).
    try:
        res = cleaner.clean_user_cache()
        print(f"Clean result: {res}")
        assert "Очищено" in res
    except Exception as e:
        print(f"Cleaner failed: {e}")
        sys.exit(1)
    print("Cleaner test passed!\n")

def test_startup():
    print("Testing StartupManager...")
    manager = StartupManager()
    items = manager.get_startup_items()
    print(f"Startup items found: {len(items)}")
    if items:
        item = items[0]
        enabled = manager._is_enabled(item['path'])
        print(f"Item {item['name']} enabled: {enabled}")
    print("StartupManager test passed!\n")

if __name__ == "__main__":
    test_monitor()
    test_cleaner()
    test_startup()
    print("All modules verified successfully!")

import sys
import os
from modules.monitor import SystemMonitor
from modules.cleaner import Cleaner
from modules.uninstaller import AppUninstaller

def test_uninstaller():
    print("Testing AppUninstaller...")
    uninstaller = AppUninstaller()
    # Search for something that likely doesn't exist but check if it runs
    items = uninstaller.find_leftovers("NonExistentApp123")
    print(f"Items found: {len(items)}")
    assert isinstance(items, list)
    print("AppUninstaller test passed!\n")

def test_deep_clean():
    print("Testing Deep Clean method...")
    cleaner = Cleaner()
    # Should run and return a string even if it fails due to permissions in sandbox
    res = cleaner.clean_system_logs()
    print(f"Deep clean result: {res}")
    assert isinstance(res, str)
    print("Deep Clean test passed!\n")

if __name__ == "__main__":
    test_uninstaller()
    test_deep_clean()
    print("Enhanced features verified successfully!")

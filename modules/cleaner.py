import os
import shutil
from pathlib import Path
import subprocess

class Cleaner:
    def __init__(self):
        self.user_home = Path.home()

    def _get_size(self, path: str) -> int:
        try:
            return int(subprocess.check_output(['du', '-sk', path]).split()[0].decode())
        except:
            return 0

    def clean_user_cache(self):
        """Очистка только пользовательских кэшей"""
        paths = [
            self.user_home / "Library/Caches",
            self.user_home / "Library/Logs",
            self.user_home / ".cache",
            Path("/tmp")
        ]
        freed = 0
        for p in paths:
            if p.exists():
                size_before = self._get_size(str(p))
                for item in p.iterdir():
                    try:
                        if item.is_dir():
                            shutil.rmtree(item, ignore_errors=True)
                        else:
                            item.unlink(missing_ok=True)
                    except:
                        continue
                size_after = self._get_size(str(p))
                freed += max(0, size_before - size_after)
        return f"Очищено пользовательских кэшей: ~{freed//1024} МБ"
    
    def clean_temp(self):
        """Быстрая очистка /tmp"""
        return self.clean_user_cache()  # уже включает /tmp

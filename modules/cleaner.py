import os
import shutil
from pathlib import Path
import subprocess

class Cleaner:
    """
    Module for cleaning up system and user cache files, temporary data, and logs.
    Includes safe deletion logic and error handling for permission-restricted areas.
    """
    def __init__(self):
        self.user_home = Path.home()

    def _get_size(self, path: str) -> int:
        try:
            return int(subprocess.check_output(['du', '-sk', path]).split()[0].decode())
        except:
            return 0

    def clean_user_cache(self):
        """Cleans user-specific caches and temporary files (Caches, Logs, Chrome, etc.)."""
        paths = [
            self.user_home / "Library/Caches",
            self.user_home / "Library/Logs",
            self.user_home / "Library/Developer/Xcode/DerivedData",
            self.user_home / "Library/Caches/Google/Chrome",
            self.user_home / "Library/Caches/com.spotify.client",
            self.user_home / ".cache",
            Path("/tmp")
        ]
        freed = 0
        for p in paths:
            if p.exists():
                try:
                    size_before = self._get_size(str(p))
                    for item in p.iterdir():
                        try:
                            if item.is_dir():
                                shutil.rmtree(item)
                            else:
                                item.unlink()
                        except (PermissionError, OSError):
                            continue
                    size_after = self._get_size(str(p))
                    freed += max(0, size_before - size_after)
                except Exception:
                    continue
        return f"Очищено пользовательских кэшей: ~{freed//1024} МБ"
    
    def clean_temp(self):
        """Быстрая очистка /tmp"""
        return self.clean_user_cache()  # уже включает /tmp

    def clean_system_logs(self):
        """Очистка системных логов (требует sudo)"""
        path = Path("/Library/Logs")
        freed = 0
        if path.exists():
            try:
                size_before = self._get_size(str(path))
                # Мы не удаляем саму папку /Library/Logs, только вложенные файлы/папки
                for item in path.iterdir():
                    try:
                        # В macOS /Library/Logs часто защищена, удаляем через sudo если нужно
                        # Но здесь пытаемся через python, так как AirBoost может быть запущен с sudo
                        if item.is_dir():
                            shutil.rmtree(item)
                        else:
                            item.unlink()
                    except:
                        continue
                size_after = self._get_size(str(path))
                freed = max(0, size_before - size_after)
            except Exception as e:
                return f"Ошибка доступа к системным логам: {e}"
        return f"Очищено системных логов: ~{freed//1024} МБ"

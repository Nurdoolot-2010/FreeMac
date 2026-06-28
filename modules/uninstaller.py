import os
import shutil
from pathlib import Path

class AppUninstaller:
    """
    Модуль для поиска остаточных файлов приложений (Application Support, Preferences, Caches).
    """
    def __init__(self):
        self.home = Path.home()
        self.search_paths = [
            self.home / "Library/Application Support",
            self.home / "Library/Caches",
            self.home / "Library/Preferences",
            self.home / "Library/Logs",
            self.home / "Library/Saved Application State"
        ]

    def find_leftovers(self, app_name: str):
        """Ищет файлы и папки, связанные с именем приложения."""
        if len(app_name) < 3:
            return []

        found_items = []
        app_name_lower = app_name.lower()

        for base_path in self.search_paths:
            if base_path.exists():
                try:
                    for item in base_path.iterdir():
                        if app_name_lower in item.name.lower():
                            size = self._get_size(item)
                            found_items.append({
                                "name": item.name,
                                "path": str(item),
                                "size": size,
                                "readable_size": f"{size / 1024:.1f} KB" if size < 1024*1024 else f"{size / (1024*1024):.1f} MB"
                            })
                except Exception:
                    continue

        return found_items

    def _get_size(self, path: Path):
        """Рекурсивно считает размер папки или файла."""
        if path.is_file():
            return path.stat().st_size
        total = 0
        try:
            for root, dirs, files in os.walk(path):
                for f in files:
                    fp = os.path.join(root, f)
                    if not os.path.islink(fp):
                        total += os.path.getsize(fp)
        except Exception:
            pass
        return total

    def delete_item(self, path_str: str):
        """Удаляет найденный элемент."""
        path = Path(path_str)
        try:
            if path.is_dir():
                shutil.rmtree(path)
            else:
                path.unlink()
            return True
        except Exception as e:
            print(f"Ошибка удаления: {e}")
            return False

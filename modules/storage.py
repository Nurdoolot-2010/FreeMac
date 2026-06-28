import shutil
import os
from pathlib import Path

class StorageAnalyzer:
    """
    Module for analyzing disk space usage and identifying large files.
    """

    def get_disk_usage(self):
        """Returns disk usage information (Total, Used, Free, Percent)."""
        total, used, free = shutil.disk_usage("/")
        return {
            "total": f"{total / (1024**3):.2f} GB",
            "used": f"{used / (1024**3):.2f} GB",
            "free": f"{free / (1024**3):.2f} GB",
            "percent": f"{(used / total) * 100:.1f}%"
        }

    def find_large_files(self, top_n=20):
        """
        Ищет самые большие файлы в домашней папке пользователя.
        Это может быть долго, поэтому ищем только в загрузках и документах для скорости.
        """
        home = Path.home()
        target_dirs = [home / "Downloads", home / "Documents"]
        large_files = []

        for target in target_dirs:
            if target.exists():
                for root, _, files in os.walk(target):
                    for name in files:
                        try:
                            file_path = Path(root) / name
                            if not file_path.is_symlink():
                                size = file_path.stat().st_size
                                large_files.append({
                                    "name": name,
                                    "path": str(file_path),
                                    "size": size,
                                    "readable_size": f"{size / (1024**2):.2f} MB"
                                })
                        except Exception:
                            continue
        
        # Сортировка по размеру
        large_files.sort(key=lambda x: x['size'], reverse=True)
        return large_files[:top_n]

class FileOrganizer: 
    """
    Module for automatically organizing files into category-based folders.
    Sorts files into Images, Documents, Archives, etc.
    """
    def __init__(self): 
        self.home = Path.home() 

    def organize_folder(self, folder_name: str) -> str: 
        folder_path = self.home / folder_name 
        if not folder_path.exists(): 
            return f"Папка {folder_name} не найдена." 

        # Создаём папки для сортировки 
        categories = { 
            "Images": [".jpg", ".jpeg", ".png", ".gif", ".heic", ".webp"], 
            "Documents": [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".txt", ".md"], 
            "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"], 
            "Videos": [".mp4", ".mov", ".mkv", ".avi"], 
            "Audio": [".mp3", ".wav", ".m4a", ".flac"], 
            "Code": [".py", ".js", ".html", ".css", ".java", ".cpp"] 
        } 

        moved = 0 
        for file in folder_path.iterdir(): 
            if file.is_file() and not file.name.startswith('.'): 
                moved_file = False 
                for category, extensions in categories.items(): 
                    if file.suffix.lower() in extensions: 
                        target_dir = folder_path / category 
                        target_dir.mkdir(exist_ok=True) 
                        try: 
                            shutil.move(str(file), str(target_dir / file.name)) 
                            moved += 1 
                            moved_file = True 
                            break 
                        except: 
                            continue 
                if not moved_file: 
                    # Неизвестные файлы → в папку "Other" 
                    other_dir = folder_path / "Other" 
                    other_dir.mkdir(exist_ok=True) 
                    try:
                        shutil.move(str(file), str(other_dir / file.name)) 
                        moved += 1 
                    except:
                        continue

        return f"✅ В папке {folder_name} обработано и отсортировано {moved} файлов."

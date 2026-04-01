import os
import shutil
from pathlib import Path

class FileOrganizer:
    """
    Модуль для автоматической сортировки файлов по категориям.
    """
    
    def __init__(self):
        self.categories = {
            "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".heic"],
            "Documents": [".pdf", ".doc", ".docx", ".txt", ".rtf", ".xls", ".xlsx", ".ppt", ".pptx", ".pages", ".numbers", ".key"],
            "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".dmg", ".pkg"],
            "Media": [".mp3", ".wav", ".mp4", ".mov", ".avi", ".mkv"],
            "Scripts": [".py", ".sh", ".js", ".html", ".css", ".json"]
        }

    def organize_folder(self, folder_name):
        """
        Сортирует файлы в указанной папке пользователя (Downloads, Documents, Desktop).
        """
        target_path = Path.home() / folder_name
        if not target_path.exists():
            return f"Ошибка: Папка {folder_name} не найдена."

        moved_count = 0
        summary = []

        # Создаем папки категорий если их нет
        for category in self.categories:
            (target_path / category).mkdir(exist_ok=True)

        # Перебираем файлы
        for item in target_path.iterdir():
            if item.is_file() and not item.name.startswith('.'):
                extension = item.suffix.lower()
                moved = False
                
                for category, extensions in self.categories.items():
                    if extension in extensions:
                        try:
                            dest = target_path / category / item.name
                            # Если файл с таким именем уже есть, добавляем индекс
                            if dest.exists():
                                dest = target_path / category / f"{item.stem}_{int(os.path.getmtime(item))}{extension}"
                            
                            shutil.move(str(item), str(dest))
                            moved_count += 1
                            moved = True
                            break
                        except Exception as e:
                            summary.append(f"Ошибка при перемещении {item.name}: {e}")
                
                # Если расширение не в списке, можно переместить в "Other"
                if not moved:
                    other_dir = target_path / "Other"
                    other_dir.mkdir(exist_ok=True)
                    try:
                        shutil.move(str(item), str(other_dir / item.name))
                        moved_count += 1
                    except:
                        pass

        if moved_count > 0:
            return f"✅ Успешно! Перемещено файлов в {folder_name}: {moved_count}"
        else:
            return f"ℹ️ В папке {folder_name} уже идеальный порядок!"

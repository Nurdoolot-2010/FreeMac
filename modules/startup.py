import subprocess
import os
from pathlib import Path

class StartupManager:
    """
    Модуль для управления автозагрузкой macOS (LaunchAgents, LaunchDaemons).
    """

    def __init__(self):
        self.paths = [
            Path.home() / "Library/LaunchAgents",
            Path("/Library/LaunchAgents"),
            Path("/Library/LaunchDaemons")
        ]

    def get_startup_items(self):
        """Возвращает список элементов автозагрузки (plist файлов)."""
        items = []
        for path in self.paths:
            if path.exists():
                for plist in path.glob("*.plist"):
                    items.append({
                        "name": plist.stem,
                        "path": str(plist),
                        "enabled": self._is_enabled(plist)
                    })
        return items

    def _is_enabled(self, plist_path):
        """Проверяет, включен ли элемент (наличие в списке launchctl)."""
        # В macOS это сложнее, чем просто наличие файла, но для простоты
        # считаем, что наличие файла в папке LaunchAgents означает автозапуск.
        return True

    def disable_item(self, name):
        """Отключает элемент (переименовывает в .disabled)."""
        for path in self.paths:
            plist = path / f"{name}.plist"
            if plist.exists():
                disabled_plist = path / f"{name}.plist.disabled"
                try:
                    os.rename(plist, disabled_plist)
                    return f"Элемент {name} отключен."
                except Exception as e:
                    return f"Ошибка при отключении {name}: {e}"
        return f"Элемент {name} не найден."

    def enable_item(self, name):
        """Включает элемент (убирает расширение .disabled)."""
        for path in self.paths:
            disabled_plist = path / f"{name}.plist.disabled"
            if disabled_plist.exists():
                plist = path / f"{name}.plist"
                try:
                    os.rename(disabled_plist, plist)
                    return f"Элемент {name} включен."
                except Exception as e:
                    return f"Ошибка при включении {name}: {e}"
        return f"Элемент {name}.disabled не найден."

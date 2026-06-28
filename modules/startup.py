import subprocess
import os
from pathlib import Path

class StartupManager:
    """
    Module for managing macOS startup items (LaunchAgents, LaunchDaemons).
    Allows listing, enabling, and disabling background services.
    """

    def __init__(self):
        self.paths = [
            Path.home() / "Library/LaunchAgents",
            Path("/Library/LaunchAgents"),
            Path("/Library/LaunchDaemons")
        ]

    def get_startup_items(self):
        """Returns a list of startup items (plist files) found in system and user directories."""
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
        """Проверяет, включен ли элемент через launchctl list."""
        try:
            label = Path(plist_path).stem
            output = subprocess.check_output(["launchctl", "list"], stderr=subprocess.DEVNULL, text=True)
            return label in output
        except Exception:
            # Если launchctl недоступен или ошибка, возвращаем True (файл существует)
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

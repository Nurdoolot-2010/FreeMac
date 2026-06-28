import subprocess
from pathlib import Path

class PowerOptimizer:
    """
    Module for optimizing macOS power management settings using pmset.
    Tailored specifically for Intel-based MacBook Air 2020 models.
    """
    def apply_best_power_settings(self):
        """Applies optimal power settings for Intel MacBook Air 2020."""
        commands = [
            ["sudo", "pmset", "-b", "displaysleep", "5", "disksleep", "10", "sleep", "15", "tcpkeepalive", "1"],
            ["sudo", "pmset", "-c", "displaysleep", "10", "disksleep", "15", "sleep", "30"],
            ["sudo", "pmset", "-u", "displaysleep", "10", "disksleep", "15", "sleep", "30"]
        ]
        
        success = True
        for cmd in commands:
            try:
                subprocess.run(cmd, check=True, capture_output=True, text=True)
            except subprocess.CalledProcessError as e:
                if "must be run as root" in e.stderr.lower():
                    return "❌ Нужно ввести пароль администратора (sudo). Запусти AirBoost через терминал: sudo python3 airboost.py"
                success = False
                print(f"pmset warning: {e.stderr.strip()}")
        
        if success:
            return "✅ Настройки питания применены (оптимально для Intel MacBook Air 2020)"
        return "⚠️ Настройки применены частично. Запусти с sudo для полного эффекта."

    def restore_default_settings(self):
        try:
            subprocess.run(["sudo", "pmset", "restoredefaults"], check=True)
            return "✅ Восстановлены настройки питания по умолчанию"
        except:
            return "❌ Для восстановления запусти с sudo"

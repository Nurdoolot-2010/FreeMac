import psutil
import subprocess
import os

class SystemMonitor:
    """
    Модуль для мониторинга ресурсов системы (CPU, RAM, Температура, Сеть).
    """

    def __init__(self):
        # Храним предыдущие значения для расчета скорости сети
        self.prev_net_io = psutil.net_io_counters()

    def get_cpu_usage(self):
        """Возвращает процент использования CPU."""
        return psutil.cpu_percent(interval=1)

    def get_ram_usage(self):
        """Возвращает процент использования RAM."""
        ram = psutil.virtual_memory()
        return ram.percent

    def get_temperature(self):
        """
        Пытается получить температуру процессора.
        В macOS это часто требует сторонних утилит типа 'osx-cpu-temp'.
        """
        try:
            # Попытка использовать osx-cpu-temp если установлена
            output = subprocess.check_output(['osx-cpu-temp'], stderr=subprocess.STDOUT).decode('utf-8')
            return output.strip()
        except (subprocess.CalledProcessError, FileNotFoundError):
            try:
                # Попытка через powermetrics (требует sudo, может не сработать без пароля)
                # Это более сложный способ, здесь вернем заглушку если не сработало
                return "Нужен osx-cpu-temp"
            except:
                return "N/A"

    def get_current_frequency(self):
        """Возвращает текущую частоту CPU (через sysctl в macOS)."""
        try:
            # macOS: sysctl -n hw.cpufrequency
            freq_hz = subprocess.check_output(['sysctl', '-n', 'hw.cpufrequency']).decode('utf-8')
            freq_mhz = int(freq_hz) / 1000000
            return f"{freq_mhz:.0f} MHz"
        except Exception:
            # Fallback на psutil (может не работать на macOS корректно)
            freq = psutil.cpu_freq()
            if freq:
                return f"{freq.current:.0f} MHz"
            return "N/A"

    def get_network_speed(self, interval=2):
        """Рассчитывает скорость загрузки и отдачи (в КБ/с)."""
        new_net_io = psutil.net_io_counters()
        
        sent = (new_net_io.bytes_sent - self.prev_net_io.bytes_sent) / interval / 1024 # KB/s
        recv = (new_net_io.bytes_recv - self.prev_net_io.bytes_recv) / interval / 1024 # KB/s
        
        self.prev_net_io = new_net_io
        
        return {
            "sent": f"{sent:.1f} KB/s",
            "recv": f"{recv:.1f} KB/s"
        }

    def get_system_info(self):
        """Возвращает общую информацию о системе (для Dashboard)."""
        return {
            "os": "macOS Sequoia 15.7.4",
            "model": "MacBook Air 2020 (Intel)",
            "processor": "1.1 GHz Quad-Core Intel Core i5",
            "memory": "16 GB 3733 MHz LPDDR4X"
        }

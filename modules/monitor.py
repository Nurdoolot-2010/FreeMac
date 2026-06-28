import psutil
import subprocess
import os
import platform

class SystemMonitor:
    """
    Module for monitoring system resources (CPU, RAM, Temperature, Network).
    Provides real-time data and hardware information.
    """

    def __init__(self):
        # Храним предыдущие значения для расчета скорости сети
        self.prev_net_io = psutil.net_io_counters()

    def get_cpu_usage(self):
        """Returns the CPU usage percentage."""
        return psutil.cpu_percent(interval=1)

    def get_ram_usage(self):
        """Returns the RAM usage percentage."""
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
            return "N/A (нужен osx-cpu-temp)"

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

    def get_gpu_info(self):
        """Возвращает модель GPU через system_profiler."""
        try:
            output = subprocess.check_output(['system_profiler', 'SPDisplayDataType'], text=True, stderr=subprocess.DEVNULL)
            for line in output.split('\n'):
                if "Chipset Model" in line or "Модель чипсета" in line:
                    return line.split(":")[1].strip()
        except Exception:
            pass
        return "Intel Iris Plus"

    def get_system_info(self):
        """Возвращает динамическую информацию о системе."""
        try:
            os_ver = platform.mac_ver()[0]
            os_str = f"macOS {os_ver}" if os_ver else f"{platform.system()} {platform.release()}"

            try:
                model = subprocess.check_output(['sysctl', '-n', 'hw.model'], text=True).strip()
            except:
                model = "MacBook Air"

            try:
                processor = subprocess.check_output(['sysctl', '-n', 'machdep.cpu.brand_string'], text=True).strip()
            except:
                processor = "Intel Core i5"

            mem_gb = round(psutil.virtual_memory().total / (1024**3))
            memory = f"{mem_gb} GB"

            return {
                "os": os_str,
                "model": model,
                "processor": processor,
                "memory": memory
            }
        except Exception:
            return {
                "os": "macOS",
                "model": "MacBook Air",
                "processor": "Intel Core",
                "memory": "8 GB"
            }

if __name__ == "__main__":
    monitor = SystemMonitor()
    print("--- System Info ---")
    for k, v in monitor.get_system_info().items():
        print(f"{k}: {v}")
    print(f"GPU: {monitor.get_gpu_info()}")
    print(f"Temp: {monitor.get_temperature()}")
    print(f"CPU Usage: {monitor.get_cpu_usage()}%")
    print(f"RAM Usage: {monitor.get_ram_usage()}%")

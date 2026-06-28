import subprocess
import re

class BatteryDiagnostics:
    """
    Module for retrieving detailed macOS battery information using 'ioreg'.
    Tracks health, cycle count, temperature, and charging status.
    """

    def get_battery_info(self):
        """Returns key battery parameters: health, cycles, charge, temperature."""
        try:
            # Получаем данные из ioreg
            output = subprocess.check_output(["ioreg", "-rn", "AppleSmartBattery"], text=True)
            
            # Извлекаем нужные значения через регулярные выражения
            capacity = int(re.search(r'"MaxCapacity" = (\d+)', output).group(1))
            design_capacity = int(re.search(r'"DesignCapacity" = (\d+)', output).group(1))
            current_capacity = int(re.search(r'"CurrentCapacity" = (\d+)', output).group(1))
            cycles = int(re.search(r'"CycleCount" = (\d+)', output).group(1))
            temperature = int(re.search(r'"Temperature" = (\d+)', output).group(1)) / 100 # ioreg возвращает в сотнях градусов
            
            health = (capacity / design_capacity) * 100
            charge_percent = (current_capacity / capacity) * 100

            return {
                "health": f"{health:.1f}%",
                "cycles": cycles,
                "current_charge": f"{charge_percent:.1f}%",
                "max_capacity": f"{capacity} mAh",
                "design_capacity": f"{design_capacity} mAh",
                "temperature": f"{temperature:.1f} °C",
                "is_charging": "Yes" if '"IsCharging" = Yes' in output else "No"
            }
        except Exception as e:
            print(f"Ошибка получения данных батареи: {e}")
            return {
                "health": "N/A",
                "cycles": "N/A",
                "current_charge": "N/A",
                "max_capacity": "N/A",
                "design_capacity": "N/A",
                "temperature": "N/A",
                "is_charging": "N/A"
            }

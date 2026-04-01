import psutil

class ProcessManager:
    """
    Модуль для управления процессами (получение списка тяжелых задач, завершение процессов).
    """

    def get_top_processes(self, count=10, sort_by='cpu'):
        """Возвращает список топ-N процессов, отсортированных по CPU или RAM."""
        processes = []
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
            try:
                info = proc.info
                # Фильтруем None значения, чтобы не было ошибок при сортировке
                if info['cpu_percent'] is None: info['cpu_percent'] = 0.0
                if info['memory_percent'] is None: info['memory_percent'] = 0.0
                if info['name'] is None: info['name'] = "Unknown"
                processes.append(info)
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                pass

        # Сортировка
        if sort_by == 'cpu':
            processes.sort(key=lambda x: x['cpu_percent'], reverse=True)
        else:
            processes.sort(key=lambda x: x['memory_percent'], reverse=True)

        return processes[:count]

    def kill_process(self, pid):
        """Пытается завершить процесс по его PID."""
        try:
            p = psutil.Process(pid)
            p.terminate() # Мягкое завершение
            return f"Процесс {pid} завершен."
        except Exception as e:
            return f"Ошибка при завершении процесса {pid}: {e}"

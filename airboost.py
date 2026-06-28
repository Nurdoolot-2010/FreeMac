import customtkinter as ctk
import os
import sys
import json
import threading
from datetime import datetime
from PIL import Image

# Импорт модулей AirBoost
from modules.cleaner import Cleaner
from modules.startup import StartupManager
from modules.monitor import SystemMonitor
from modules.power import PowerOptimizer
from modules.storage import StorageAnalyzer, FileOrganizer
from modules.battery import BatteryDiagnostics
from modules.tasks import ProcessManager
from modules.uninstaller import AppUninstaller

class AirBoostApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Проверка macOS
        if sys.platform != "darwin":
            self.show_warning("AirBoost предназначен только для macOS!")

        # Конфигурация окна (дизайн 2026)
        ctk.set_appearance_mode("dark") 
        ctk.set_default_color_theme("dark-blue") 
        
        self.title("AirBoost — Ускоритель MacBook Air") 
        self.geometry("1100x780") 
        self.resizable(False, False) 
        self.configure(fg_color="#0a0a0a") # Более глубокий черный для фона

        # Инициализация модулей
        self.cleaner = Cleaner()
        self.startup = StartupManager()
        self.monitor = SystemMonitor()
        self.power = PowerOptimizer()
        self.storage = StorageAnalyzer()
        self.organizer = FileOrganizer()
        self.battery = BatteryDiagnostics()
        self.tasks = ProcessManager()
        self.uninstaller = AppUninstaller()

        # Загрузка конфига
        self.load_config()

        # Построение интерфейса
        self.create_widgets()
        
        # Запуск фонового мониторинга
        self.update_monitoring()

    def load_config(self):
        try:
            with open("airboost_config.json", "r") as f:
                self.config = json.load(f)
        except Exception:
            self.config = {
                "last_optimization": "Никогда",
                "enabled_tweaks": [],
                "user_name": "Jack"
            }

    def save_config(self):
        try:
            with open("airboost_config.json", "w") as f:
                json.dump(self.config, f, indent=2)
        except Exception as e:
            print(f"Ошибка сохранения конфига: {e}")

    def create_widgets(self):
        # Главный Tabview с красивым видом (Glassmorphism style)
        self.tabview = ctk.CTkTabview(self, corner_radius=25, border_width=1, border_color="#1f1f1f",
                                      fg_color="#0f0f0f",
                                      segmented_button_fg_color="#161616",
                                      segmented_button_selected_color="#00ff9d",
                                      segmented_button_selected_hover_color="#00cc7a",
                                      segmented_button_unselected_hover_color="#222222")
        self.tabview.pack(fill="both", expand=True, padx=30, pady=(20, 10)) 

        self.tabview.add("Dashboard")
        self.tabview.add("Очистка")
        self.tabview.add("Автозагрузка")
        self.tabview.add("Мониторинг")
        self.tabview.add("Питание")
        self.tabview.add("Хранилище")
        self.tabview.add("Порядок в файлах")
        self.tabview.add("Батарея")
        self.tabview.add("Диспетчер задач")
        self.tabview.add("Деинсталлятор")

        self.setup_dashboard()
        self.setup_cleaner()
        self.setup_startup()
        self.setup_monitoring_tab()
        self.setup_power()
        self.setup_storage()
        self.setup_files_organizer()
        self.setup_battery()
        self.setup_tasks()
        self.setup_uninstaller()

        # Кнопка выхода (вынесена из табвью для стиля)
        self.exit_button = ctk.CTkButton(self, text="Выйти из AirBoost", command=self.on_exit, 
                                       fg_color="transparent", border_width=1, border_color="#ff4b4b",
                                       text_color="#ff4b4b",
                                       hover_color="#331111", width=200, height=35, corner_radius=10)
        self.exit_button.pack(side="bottom", pady=(5, 15))

    def calculate_health_score(self):
        """Рассчитывает общий индекс здоровья системы (0-100)"""
        try:
            # 1. Свободное место (30%)
            usage = self.storage.get_disk_usage()
            free_percent = 100 - float(usage['percent'].replace('%', ''))

            # 2. RAM (30%)
            ram_usage = self.monitor.get_ram_usage()
            ram_health = 100 - ram_usage

            # 3. Батарея (40%)
            batt_info = self.battery.get_battery_info()
            if batt_info['health'] != "N/A":
                batt_health = float(batt_info['health'].replace('%', ''))
            else:
                batt_health = 100 # Если нет данных, считаем за 100

            score = (free_percent * 0.3) + (ram_health * 0.3) + (batt_health * 0.4)
            return min(100, max(0, score))
        except:
            return 85

    # --- Dashboard ---
    def setup_dashboard(self):
        dashboard = self.tabview.tab("Dashboard")
        
        # Заголовок
        title = ctk.CTkLabel(dashboard, text="AirBoost", 
                             font=ctk.CTkFont(family="SF Pro Display", size=48, weight="bold"),
                             text_color="#00ff9d")
        title.pack(pady=(40, 8)) 
        
        subtitle = ctk.CTkLabel(dashboard, text="Премиальная оптимизация вашего Mac",
                                font=ctk.CTkFont(size=18), text_color="#888888")
        subtitle.pack(pady=(0, 25))

        # Секция здоровья системы
        health_frame = ctk.CTkFrame(dashboard, fg_color="transparent")
        health_frame.pack(pady=5, padx=60, fill="x")

        score = self.calculate_health_score()
        score_color = "#00ff9d" if score > 70 else "#ffcc00" if score > 40 else "#ff4b4b"

        ctk.CTkLabel(health_frame, text=f"Индекс здоровья: {int(score)}%",
                     font=ctk.CTkFont(size=16, weight="bold"), text_color=score_color).pack(side="left", padx=10)

        self.health_bar = ctk.CTkProgressBar(health_frame, height=12, corner_radius=6,
                                            progress_color=score_color, fg_color="#1a1a1a")
        self.health_bar.pack(side="right", fill="x", expand=True, padx=20)
        self.health_bar.set(score/100)
        
        # Большая статус-карточка 
        main_card = ctk.CTkFrame(dashboard, corner_radius=24, fg_color="#121212", border_width=1, border_color="#1f1f1f")
        main_card.pack(pady=10, padx=60, fill="x") 
        
        ctk.CTkLabel(main_card, text="Текущий статус системы", font=ctk.CTkFont(size=18, weight="bold")).pack(pady=(25,15)) 
        
        # Характеристики в виде сетки (2 колонки) 
        specs_frame = ctk.CTkFrame(main_card, fg_color="transparent") 
        specs_frame.pack(pady=(0, 20), padx=40, fill="x") 
        
        # Получаем данные из монитора
        info = self.monitor.get_system_info()
        usage = self.storage.get_disk_usage()

        specs = [ 
            ("Процессор", info['processor']), 
            ("Память", info['memory']), 
            ("Графика", self.monitor.get_gpu_info()),
            ("macOS", info['os']), 
            ("Свободное место", f"≈ {usage['free']}"), 
            ("Температура CPU", "— °C") 
        ] 
        
        self.spec_labels = {} # Для обновления в реальном времени

        for i, (key, value) in enumerate(specs): 
            frame = ctk.CTkFrame(specs_frame, fg_color="#252525", corner_radius=12) 
            frame.grid(row=i//2, column=i%2, padx=8, pady=6, sticky="ew") 
            
            ctk.CTkLabel(frame, text=key, font=ctk.CTkFont(size=13), text_color="#888888").pack(pady=(8,2), anchor="w", padx=14) 
            val_label = ctk.CTkLabel(frame, text=value, font=ctk.CTkFont(size=15, weight="bold"), text_color="#00ff9d")
            val_label.pack(pady=(0,8), anchor="w", padx=14)
            self.spec_labels[key] = val_label
        
        specs_frame.columnconfigure((0,1), weight=1) 
        
        # Большая кнопка оптимизации 
        self.opt_button = ctk.CTkButton(dashboard, text="🚀 Запустить полную оптимизацию", 
                                     font=ctk.CTkFont(size=22, weight="bold"), 
                                     height=75, corner_radius=20, 
                                     fg_color="#00ff9d", text_color="black", 
                                     hover_color="#00cc7a",
                                     command=self.quick_optimization) 
        self.opt_button.pack(pady=45, padx=120, fill="x") 
        
        # Нижняя подсказка 
        tip = ctk.CTkLabel(dashboard, text="Для максимального результата запускайте программу с правами администратора (sudo)", 
                           text_color="#666666", font=ctk.CTkFont(size=13)) 
        tip.pack(pady=10)

        # Метка последней оптимизации (скрытая в статус-баре или отдельная)
        self.last_opt_info = ctk.CTkLabel(dashboard, text=f"Последняя оптимизация: {self.config.get('last_optimization', 'Никогда')}", 
                                         font=ctk.CTkFont(size=12), text_color="#444444")
        self.last_opt_info.pack(pady=5)

    def quick_optimization(self):
        # Выполняем набор действий
        res1 = self.cleaner.clean_user_cache()
        res2 = self.power.apply_best_power_settings()
        
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.config["last_optimization"] = now
        self.last_opt_info.configure(text=f"Последняя оптимизация: {now}")
        self.save_config()
        
        # Показываем результат (временное сообщение)
        success_msg = ctk.CTkLabel(self.tabview.tab("Dashboard"), text="Оптимизация завершена успешно! ✨", 
                                  text_color="#00ff9d", font=ctk.CTkFont(size=14, weight="bold"))
        success_msg.pack(pady=5)
        self.after(5000, success_msg.destroy)

    # --- Очистка ---
    def setup_cleaner(self):
        tab = self.tabview.tab("Очистка")
        ctk.CTkLabel(tab, text="Очистка системы", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=20)
        
        self.clean_log = ctk.CTkTextbox(tab, width=700, height=350, fg_color="#1a1a1a", border_width=1, border_color="#333333")
        self.clean_log.pack(pady=10, padx=40)

        btn_frame = ctk.CTkFrame(tab, fg_color="transparent")
        btn_frame.pack(pady=20)

        ctk.CTkButton(btn_frame, text="🗑️ Очистить кэш", height=45, corner_radius=12,
                      command=lambda: self.run_clean_task(self.cleaner.clean_user_cache)).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="📁 Временные файлы", height=45, corner_radius=12,
                      command=lambda: self.run_clean_task(self.cleaner.clean_temp)).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="💀 Глубокая очистка (Sudo)", height=45, corner_radius=12, fg_color="#ff4b4b", hover_color="#cc0000",
                      command=lambda: self.run_clean_task(self.cleaner.clean_system_logs)).pack(side="left", padx=10)

    def run_clean_task(self, task):
        result = task()
        self.clean_log.insert("end", f"[{datetime.now().strftime('%H:%M:%S')}] {result}\n")
        self.clean_log.see("end")

    # --- Автозагрузка ---
    def setup_startup(self):
        tab = self.tabview.tab("Автозагрузка")
        ctk.CTkLabel(tab, text="Менеджер автозагрузки", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=20)
        
        self.startup_frame = ctk.CTkScrollableFrame(tab, width=750, height=450, fg_color="#1a1a1a", border_width=1, border_color="#333333")
        self.startup_frame.pack(pady=10, padx=40)
        
        self.refresh_startup()

    def refresh_startup(self):
        for widget in self.startup_frame.winfo_children():
            widget.destroy()
            
        items = self.startup.get_startup_items()
        for item in items:
            frame = ctk.CTkFrame(self.startup_frame, fg_color="#252525", corner_radius=8)
            frame.pack(fill="x", pady=4, padx=10)
            
            ctk.CTkLabel(frame, text=item['name'], font=ctk.CTkFont(size=14), width=450, anchor="w").pack(side="left", padx=15, pady=10)
            
            status_color = "#00ff9d" if item['enabled'] else "#ff4b4b"
            status_text = "Активен" if item['enabled'] else "Отключен"
            ctk.CTkLabel(frame, text=status_text, text_color=status_color, font=ctk.CTkFont(size=12, weight="bold")).pack(side="right", padx=20)

    # --- Мониторинг ---
    def setup_monitoring_tab(self):
        tab = self.tabview.tab("Мониторинг")
        ctk.CTkLabel(tab, text="Системные показатели", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=20)
        
        mon_frame = ctk.CTkFrame(tab, fg_color="transparent")
        mon_frame.pack(pady=10, padx=40, fill="both", expand=True)

        self.mon_cards = {}
        metrics = [
            ("Процессор (CPU)", "0%", "cpu"),
            ("Память (RAM)", "0%", "ram"),
            ("Температура", "— °C", "temp"),
            ("Частота CPU", "— MHz", "freq"),
            ("Загрузка (Net)", "0 KB/s", "net_recv"),
            ("Отдача (Net)", "0 KB/s", "net_sent")
        ]

        for i, (label, value, key) in enumerate(metrics):
            card = ctk.CTkFrame(mon_frame, fg_color="#1a1a1a", corner_radius=16, border_width=1, border_color="#333333")
            card.grid(row=i//2, column=i%2, padx=15, pady=15, sticky="nsew")
            
            ctk.CTkLabel(card, text=label, font=ctk.CTkFont(size=16), text_color="#888888").pack(pady=(20, 5))
            val_label = ctk.CTkLabel(card, text=value, font=ctk.CTkFont(size=32, weight="bold"), text_color="#00ff9d")
            val_label.pack(pady=(0, 20))
            self.mon_cards[key] = val_label

        mon_frame.columnconfigure((0,1), weight=1)
        mon_frame.rowconfigure((0,1), weight=1)

    def update_monitoring(self):
        def update():
            cpu = self.monitor.get_cpu_usage()
            ram = self.monitor.get_ram_usage()
            temp = self.monitor.get_temperature()
            freq = self.monitor.get_current_frequency()
            net = self.monitor.get_network_speed()
            
            # Обновление вкладки Мониторинг
            if hasattr(self, 'mon_cards'):
                self.mon_cards['cpu'].configure(text=f"{cpu}%")
                self.mon_cards['ram'].configure(text=f"{ram}%")
                self.mon_cards['temp'].configure(text=f"{temp}")
                self.mon_cards['freq'].configure(text=f"{freq}")
                self.mon_cards['net_recv'].configure(text=net['recv'])
                self.mon_cards['net_sent'].configure(text=net['sent'])

            # Обновление Dashboard (Температура CPU и Индекс здоровья)
            if hasattr(self, 'spec_labels') and "Температура CPU" in self.spec_labels:
                self.spec_labels["Температура CPU"].configure(text=temp)
            
            if hasattr(self, 'health_bar'):
                new_score = self.calculate_health_score()
                new_color = "#00ff9d" if new_score > 70 else "#ffcc00" if new_score > 40 else "#ff4b4b"
                self.health_bar.configure(progress_color=new_color)
                self.health_bar.set(new_score / 100)
                # Поиск метки индекса здоровья для обновления текста (опционально, но красиво)
                for slave in self.health_bar.master.pack_slaves():
                    if isinstance(slave, ctk.CTkLabel) and "Индекс здоровья" in slave.cget("text"):
                        slave.configure(text=f"Индекс здоровья: {int(new_score)}%", text_color=new_color)

            self.after(5000, self.update_monitoring)
            
        threading.Thread(target=update, daemon=True).start()

    # --- Питание ---
    def setup_power(self):
        tab = self.tabview.tab("Питание")
        ctk.CTkLabel(tab, text="Оптимизация питания", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=20)
        
        info_card = ctk.CTkFrame(tab, corner_radius=16, fg_color="#1a1a1a", border_width=1, border_color="#333333")
        info_card.pack(pady=10, padx=60, fill="x")
        
        ctk.CTkLabel(info_card, text="Настройки pmset для Intel MacBook Air 2020", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=(20,10))
        ctk.CTkLabel(info_card, text="Оптимизирует время сна, гибернацию и пробуждение по сети\nдля уменьшения нагрева и расхода батареи.", 
                     text_color="#aaaaaa", wraplength=500).pack(pady=(0,20), padx=30)
        
        ctk.CTkButton(tab, text="⚡ Применить лучшие настройки", height=50, corner_radius=12, fg_color="#00ff9d", text_color="black",
                      command=lambda: self.show_info(self.power.apply_best_power_settings())).pack(pady=15)
        
        ctk.CTkButton(tab, text="🔄 Вернуть настройки по умолчанию", height=45, corner_radius=12, fg_color="transparent", border_width=1,
                      command=lambda: self.show_info(self.power.restore_default_settings())).pack(pady=5)

    # --- Хранилище ---
    def setup_storage(self):
        tab = self.tabview.tab("Хранилище")
        ctk.CTkLabel(tab, text="Анализ дискового пространства", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=20)
        
        usage = self.storage.get_disk_usage()
        
        stats_frame = ctk.CTkFrame(tab, fg_color="transparent")
        stats_frame.pack(pady=10, padx=40, fill="x")
        
        # Индикатор прогресса (имитация занятого места)
        progress = ctk.CTkProgressBar(tab, height=12, corner_radius=6, progress_color="#00ff9d")
        progress.pack(pady=10, padx=60, fill="x")
        
        # Рассчитываем процент для прогресс-бара
        percent_val = float(usage['percent'].replace('%', '')) / 100
        progress.set(percent_val)

        ctk.CTkLabel(tab, text=f"Занято: {usage['used']} из {usage['total']} ({usage['percent']})", 
                     font=ctk.CTkFont(size=14), text_color="#aaaaaa").pack(pady=5)
        
        self.storage_log = ctk.CTkTextbox(tab, width=750, height=300, fg_color="#1a1a1a", border_width=1, border_color="#333333")
        self.storage_log.pack(pady=10, padx=40)
        
        ctk.CTkButton(tab, text="🔍 Найти большие файлы", height=45, corner_radius=12,
                      command=self.find_files).pack(pady=10)

    def find_files(self):
        self.storage_log.delete("1.0", "end")
        self.storage_log.insert("end", "🚀 Анализ папок Downloads и Documents...\n")
        
        def run_search():
            files = self.storage.find_large_files()
            for f in files:
                self.storage_log.insert("end", f"• [{f['readable_size']}] {f['name']} \n")
            self.storage_log.see("end")
        
        threading.Thread(target=run_search, daemon=True).start()

    # --- Порядок в файлах ---
    def setup_files_organizer(self):
        files_tab = self.tabview.tab("Порядок в файлах") 
        
        # Заголовок вкладки 
        ctk.CTkLabel(files_tab, text="Наведение порядка в файловой системе", 
                     font=ctk.CTkFont(size=24, weight="bold")).pack(pady=(30, 20)) 
        
        # Описание 
        ctk.CTkLabel(files_tab, text="Автоматически сортирует файлы по категориям (Images, Documents, Media и др.)", 
                     font=ctk.CTkFont(size=15), text_color="#aaaaaa").pack(pady=(0, 30)) 
        
        # Кнопки действий 
        btn_frame = ctk.CTkFrame(files_tab, fg_color="transparent") 
        btn_frame.pack(pady=10, fill="x", padx=40) 
        
        clean_downloads_btn = ctk.CTkButton(btn_frame, text="🗂 Очистить и отсортировать Downloads", 
                                            height=50, corner_radius=12, font=ctk.CTkFont(size=15),
                                            command=lambda: self.run_file_organizer("Downloads")) 
        clean_downloads_btn.pack(pady=8, fill="x") 
        
        clean_documents_btn = ctk.CTkButton(btn_frame, text="📁 Навести порядок в Documents", 
                                            height=50, corner_radius=12, font=ctk.CTkFont(size=15),
                                            command=lambda: self.run_file_organizer("Documents")) 
        clean_documents_btn.pack(pady=8, fill="x") 
        
        clean_desktop_btn = ctk.CTkButton(btn_frame, text="🖥️ Очистить Desktop", 
                                          height=50, corner_radius=12, font=ctk.CTkFont(size=15),
                                          command=lambda: self.run_file_organizer("Desktop")) 
        clean_desktop_btn.pack(pady=8, fill="x") 
        
        # Результат 
        self.files_result_text = ctk.CTkTextbox(files_tab, height=180, corner_radius=12, 
                                               fg_color="#1a1a1a", border_width=1, border_color="#333333") 
        self.files_result_text.pack(pady=20, padx=40, fill="x") 

    def run_file_organizer(self, folder):
        self.files_result_text.insert("end", f"🚀 Начинаю сортировку в {folder}...\n")
        
        def task():
            result = self.organizer.organize_folder(folder)
            self.files_result_text.insert("end", f"[{datetime.now().strftime('%H:%M:%S')}] {result}\n")
            self.files_result_text.see("end")
            
        threading.Thread(target=task, daemon=True).start()

    # --- Батарея ---
    def setup_battery(self):
        tab = self.tabview.tab("Батарея")
        ctk.CTkLabel(tab, text="Диагностика батареи", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=20)
        
        self.batt_frame = ctk.CTkFrame(tab, fg_color="transparent")
        self.batt_frame.pack(pady=10, padx=40, fill="both", expand=True)

        self.refresh_battery()
        
        ctk.CTkButton(tab, text="🔄 Обновить данные", command=self.refresh_battery).pack(pady=20)

    def refresh_battery(self):
        for widget in self.batt_frame.winfo_children():
            widget.destroy()
            
        info = self.battery.get_battery_info()
        
        # Карточки с инфо
        details = [
            ("Здоровье", info['health']),
            ("Циклы", info['cycles']),
            ("Заряд", info['current_charge']),
            ("Заряжается", info['is_charging']),
            ("Емкость (Max)", info['max_capacity']),
            ("Емкость (Design)", info['design_capacity']),
            ("Температура", info['temperature'])
        ]
        
        for i, (key, val) in enumerate(details):
            card = ctk.CTkFrame(self.batt_frame, fg_color="#1a1a1a", corner_radius=12, border_width=1, border_color="#333333")
            card.grid(row=i//2, column=i%2, padx=10, pady=10, sticky="ew")
            
            ctk.CTkLabel(card, text=key, font=ctk.CTkFont(size=14), text_color="#888888").pack(pady=(10, 2), padx=15, anchor="w")
            ctk.CTkLabel(card, text=val, font=ctk.CTkFont(size=18, weight="bold"), text_color="#00ff9d").pack(pady=(0, 10), padx=15, anchor="w")
            
        self.batt_frame.columnconfigure((0,1), weight=1)

    # --- Диспетчер задач ---
    def setup_tasks(self):
        tab = self.tabview.tab("Диспетчер задач")
        ctk.CTkLabel(tab, text="Активные процессы", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=20)
        
        self.tasks_frame = ctk.CTkScrollableFrame(tab, width=950, height=480, fg_color="#1a1a1a", border_width=1, border_color="#333333")
        self.tasks_frame.pack(pady=10, padx=50, fill="both", expand=True)
        
        controls = ctk.CTkFrame(tab, fg_color="transparent")
        controls.pack(pady=10)
        
        ctk.CTkButton(controls, text="Топ по CPU", command=lambda: self.refresh_tasks('cpu')).pack(side="left", padx=10)
        ctk.CTkButton(controls, text="Топ по RAM", command=lambda: self.refresh_tasks('ram')).pack(side="left", padx=10)
        
        self.refresh_tasks()

    def refresh_tasks(self, sort_by='cpu'):
        for widget in self.tasks_frame.winfo_children():
            widget.destroy()
            
        procs = self.tasks.get_top_processes(count=15, sort_by=sort_by)
        
        # Заголовки
        header = ctk.CTkFrame(self.tasks_frame, fg_color="#252525")
        header.pack(fill="x", pady=2)
        ctk.CTkLabel(header, text="PID", width=100).pack(side="left", padx=5)
        ctk.CTkLabel(header, text="Имя", width=450, anchor="w").pack(side="left", padx=5)
        ctk.CTkLabel(header, text="CPU %" if sort_by=='cpu' else "RAM %", width=120).pack(side="left", padx=5)
        ctk.CTkLabel(header, text="Действие", width=120).pack(side="right", padx=10)

        for p in procs:
            row = ctk.CTkFrame(self.tasks_frame, fg_color="transparent")
            row.pack(fill="x", pady=1)
            
            ctk.CTkLabel(row, text=p['pid'], width=100).pack(side="left", padx=5)
            ctk.CTkLabel(row, text=p['name'][:50], width=450, anchor="w").pack(side="left", padx=5)
            
            val = p['cpu_percent'] if sort_by=='cpu' else p['memory_percent']
            ctk.CTkLabel(row, text=f"{val:.1f}%", width=120, font=ctk.CTkFont(weight="bold"), text_color="#00ff9d").pack(side="left", padx=5)
            
            kill_btn = ctk.CTkButton(row, text="Завершить", width=120, height=30, fg_color="#ff4b4b", hover_color="#cc0000",
                                    command=lambda pid=p['pid']: self.kill_task(pid))
            kill_btn.pack(side="right", padx=10)

    def kill_task(self, pid):
        res = self.tasks.kill_process(pid)
        self.show_info(res)
        self.refresh_tasks()

    def show_info(self, message):
        # Красивое уведомление (можно было бы сделать кастомное окно, но пока так)
        print(message)
        info_win = ctk.CTkToplevel(self)
        info_win.title("AirBoost Info")
        info_win.geometry("400x200")
        info_win.attributes("-topmost", True)
        
        ctk.CTkLabel(info_win, text=message, wraplength=350, font=ctk.CTkFont(size=14)).pack(expand=True, padx=20, pady=20)
        ctk.CTkButton(info_win, text="OK", command=info_win.destroy).pack(pady=20)

    def show_warning(self, message):
        print(f"ВНИМАНИЕ: {message}")

    # --- Деинсталлятор ---
    def setup_uninstaller(self):
        tab = self.tabview.tab("Деинсталлятор")
        ctk.CTkLabel(tab, text="Поиск остатков приложений", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=20)

        search_frame = ctk.CTkFrame(tab, fg_color="transparent")
        search_frame.pack(pady=10, padx=40, fill="x")

        self.uninstaller_entry = ctk.CTkEntry(search_frame, placeholder_text="Введите имя приложения (например, Spotify)", height=45)
        self.uninstaller_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))

        ctk.CTkButton(search_frame, text="Найти файлы", width=150, height=45, command=self.run_uninstaller_search).pack(side="right")

        self.uninstaller_results = ctk.CTkScrollableFrame(tab, width=900, height=400, fg_color="#1a1a1a", border_width=1, border_color="#333333")
        self.uninstaller_results.pack(pady=20, padx=40, fill="both", expand=True)

    def run_uninstaller_search(self):
        name = self.uninstaller_entry.get()
        if not name: return

        for widget in self.uninstaller_results.winfo_children():
            widget.destroy()

        def task():
            items = self.uninstaller.find_leftovers(name)
            if not items:
                self.after(0, lambda: ctk.CTkLabel(self.uninstaller_results, text="Ничего не найдено").pack(pady=20))
                return

            for item in items:
                row = ctk.CTkFrame(self.uninstaller_results, fg_color="#252525", corner_radius=8)
                row.pack(fill="x", pady=4, padx=10)

                ctk.CTkLabel(row, text=item['name'], font=ctk.CTkFont(size=14), width=400, anchor="w").pack(side="left", padx=15, pady=10)
                ctk.CTkLabel(row, text=item['readable_size'], text_color="#888888", width=100).pack(side="left", padx=10)

                ctk.CTkButton(row, text="Удалить", fg_color="#ff4b4b", hover_color="#cc0000", width=100, height=30,
                             command=lambda p=item['path'], r=row: self.delete_uninstaller_item(p, r)).pack(side="right", padx=15)

        threading.Thread(target=task, daemon=True).start()

    def delete_uninstaller_item(self, path, row_widget):
        if self.uninstaller.delete_item(path):
            row_widget.destroy()
            self.show_info("Файл успешно удален")
        else:
            self.show_info("Ошибка при удалении")

    def on_exit(self):
        self.save_config()
        self.destroy()

if __name__ == "__main__":
    app = AirBoostApp()
    app.mainloop()

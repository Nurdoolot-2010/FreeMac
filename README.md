# AirBoost 🚀 | MacBook Air 2020 (Intel) Optimizer

**AirBoost** is a premium optimization, monitoring, and cleanup tool for your MacBook Air 2020 (Intel). Designed to make your Mac faster, cooler, and more efficient in 2026.

---

## ✨ Key Features

- **🚀 Quick Optimization**: One-click cache cleaning and power tuning.
- **📊 Advanced Monitoring**: Real-time CPU, RAM, temperature, and network speed (Download/Upload).
- **💓 System Health Score**: A dynamic index calculated from disk space, RAM usage, and battery health.
- **🔋 Battery Diagnostics**: Check Health, cycle count, and battery temperature.
- **💀 Task Manager**: View and kill heavy processes instantly.
- **🔍 App Uninstaller**: Find and remove leftover files from deleted applications.
- **🗂 File Organizer**: Automatically sort Downloads, Documents, and Desktop folders into categories (Images, Code, Media, etc.).
- **⚡ Power Optimization**: Fine-tune `pmset` settings specifically for Intel processors.

---

## 🛠 Installation & Usage

### 1. Requirements
- macOS (optimized for Sequoia 15.x).
- Python 3.11 or higher.

### 2. Clone & Install Dependencies
```bash
git clone https://github.com/Nurdoolot-2010/FreeMac.git
cd FreeMac
python3 -m pip install -r requirements.txt
```

### 3. Run
For basic features:
```bash
python3 airboost.py
```

**For full optimization (Power settings & System logs), run with sudo:**
```bash
sudo python3 airboost.py
```

---

## ⚠️ Important: Setup for Best Results

### 1. CPU Temperature
macOS restricts access to temperature sensors by default. To see the temperature in AirBoost, install the `osx-cpu-temp` utility:
- **Via Homebrew:** `brew install osx-cpu-temp`
- **Without it:** The monitoring tab will show `N/A`.

### 2. Admin Rights (sudo)
Features like changing power settings (`pmset`) and cleaning system logs require root privileges. AirBoost will warn you if it lacks these permissions.

### 3. Intel-Specific
The **Power** module uses commands specific to the Intel MacBook Air 2020. These settings may not work as expected on M1/M2/M3 MacBooks.

---

## ❓ Troubleshooting

- **"Permission Denied"**: You are running without `sudo`. Some cleanup and power functions will be disabled.
- **No Temperature Display**: Ensure `osx-cpu-temp` is installed and accessible from your terminal.
- **ModuleNotFoundError**: Ensure you ran `pip install -r requirements.txt`.
- **macOS Sequoia Permissions**: macOS may ask for permission to access your Downloads or Documents folders. Click "Allow" for the File Organizer to work.

---

## 📝 License
Distributed "as is". The author is not responsible for accidentally deleted files. Use the File Organizer and Uninstaller with care!

**Developed with ❤️ for MacBook Air 2020 owners.**

import sys
import subprocess

def pip_install(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", package])

for pkg in ["pyperclip", "winshell", "pywin32"]:
    try:
        __import__(pkg)
    except ImportError:
        pip_install(pkg)

import os
import winshell
from win32com.client import Dispatch

# --- Your settings ---
python_script = os.path.abspath("smart_task_extractor.py")  # Path to your main .py
shortcut_name = "Task Extractor.lnk"
shortcut_path = os.path.join(winshell.desktop(), shortcut_name)
icon_url = "https://icon-icons.com/download-file?file=https%3A%2F%2Fimages.icon-icons.com%2F2331%2FICO%2F512%2Ftodolist_planing_list_planlist_todo_icon_142265.ico&id=142265&pack_or_individual=pack"
icon_path = os.path.join(winshell.desktop(), "task_extractor.ico")

# --- Download the icon ---
import urllib.request
if not os.path.exists(icon_path):
    print("Downloading icon file...")
    urllib.request.urlretrieve(icon_url, icon_path)

# --- Path to pythonw.exe (no terminal window) ---
import sys
if hasattr(sys, "real_prefix") or (hasattr(sys, "base_prefix") and sys.base_prefix != sys.prefix):
    # In a virtual environment
    pythonw_path = os.path.join(sys.prefix, "pythonw.exe")
else:
    # System Python
    pythonw_path = sys.exec_prefix + "\\pythonw.exe"

shell = Dispatch('WScript.Shell')
shortcut = shell.CreateShortCut(shortcut_path)
shortcut.Targetpath = pythonw_path
shortcut.Arguments = f'"{python_script}"'
shortcut.WorkingDirectory = os.path.dirname(python_script)
shortcut.IconLocation = icon_path
shortcut.save()
print(f"Shortcut created on desktop: {shortcut_path}")

import tkinter as tk
from tkinter import messagebox
from tkinter.scrolledtext import ScrolledText
import os
import shutil
import subprocess
import getpass
import threading


def log(message):
    output_box.insert(tk.END, message + "\n")
    output_box.see(tk.END)

def run_command(command):
    try:
        process = subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            shell=True
        )
        for line in process.stdout:
            log(line.decode(errors="ignore").strip())
    except Exception as e:
        log(f"Error: {e}")


def fix_windows():
    log("Starting Windows Repair...\n")

    commands = [
        "sfc /scannow",
        "DISM /Online /Cleanup-Image /RestoreHealth"
    ]

    for cmd in commands:
        log(f"▶ Running: {cmd}")
        run_command(cmd)

    log("\n✅ Windows repair finished.\n")


def clean_folder(path):
    if not os.path.exists(path):
        return

    for item in os.listdir(path):
        item_path = os.path.join(path, item)
        try:
            if os.path.isfile(item_path) or os.path.islink(item_path):
                os.unlink(item_path)
            elif os.path.isdir(item_path):
                shutil.rmtree(item_path, ignore_errors=True)
        except:
            pass

def clean_temp():
    log("🧹 Cleaning temporary files...\n")

    username = getpass.getuser()

    temp_paths = [
        r"C:\Windows\Temp",
        fr"C:\Users\{username}\AppData\Local\Temp",
        r"C:\Windows\Prefetch"
    ]

    for path in temp_paths:
        log(f"▶ Cleaning: {path}")
        clean_folder(path)

    log("\n✅ Temp files cleaned successfully.\n")


def run_fix():
    threading.Thread(target=fix_windows).start()

def run_clean():
    threading.Thread(target=clean_temp).start()


app = tk.Tk()
app.title("Windows Cleaner & Repair Tool")
app.geometry("700x500")
app.resizable(False, False)

title = tk.Label(app, text="🛠 Windows Cleaner & Fix Tool", font=("Segoe UI", 16, "bold"))
title.pack(pady=10)

btn_frame = tk.Frame(app)
btn_frame.pack(pady=10)

fix_btn = tk.Button(
    btn_frame,
    text="🔧 Fix Windows (SFC + DISM)",
    width=30,
    height=2,
    command=run_fix
)
fix_btn.grid(row=0, column=0, padx=10)

clean_btn = tk.Button(
    btn_frame,
    text="🧹 Clean Temp Files",
    width=30,
    height=2,
    command=run_clean
)
clean_btn.grid(row=0, column=1, padx=10)

output_box = ScrolledText(app, width=85, height=20)
output_box.pack(pady=10)

footer = tk.Label(app, text="Build BY CoderAPK", fg="red")
footer.pack()

app.mainloop()

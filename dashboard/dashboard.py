import subprocess
import sys
import json
import tkinter as tk
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATUS = ROOT / "data" / "status.json"

BG = "#111827"
PANEL = "#1f2937"
FG = "#f9fafb"
GREEN = "#34d399"
BLUE = "#60a5fa"

root = tk.Tk()
root.title("Windows Toolkit ")
root.geometry("650x470")
root.configure(bg=BG)

title = tk.Label(
    root,
    text="WINDOWS TOOLKIT ",
    font=("Segoe UI", 20, "bold"),
    fg=FG,
    bg=BG
)
title.pack(pady=15)

status = tk.Label(
    root,
    text="Waiting for monitoring data...",
    font=("Segoe UI", 10),
    fg=GREEN,
    bg=BG
)
status.pack()

frame = tk.Frame(root, bg=BG)
frame.pack(fill="both", expand=True, padx=20, pady=15)

labels = {}

names = [
    "CPU",
    "RAM",
    "Disk",
    "GPU",
    "GPU Temperature",
    "Internet",
    "Processes",
    "Network Sent",
    "Network Received"
]

for index, name in enumerate(names):
    card = tk.Frame(frame, bg=PANEL, padx=12, pady=12)
    card.grid(
        row=index // 3,
        column=index % 3,
        padx=6,
        pady=6,
        sticky="nsew"
    )

    tk.Label(
        card,
        text=name,
        bg=PANEL,
        fg=BLUE,
        font=("Segoe UI", 10, "bold")
    ).pack()

    value = tk.Label(
        card,
        text="--",
        bg=PANEL,
        fg=FG,
        font=("Segoe UI", 17, "bold")
    )
    value.pack(pady=8)

    labels[name] = value

for i in range(3):
    frame.columnconfigure(i, weight=1)


def start_services():
    subprocess.Popen(
        [sys.executable, str(ROOT / "toolkit.py"), "start"],
        cwd=str(ROOT)
    )
    status.config(text="Starting background services...")

def stop_services():
    subprocess.Popen(
        [sys.executable, str(ROOT / "toolkit.py"), "stop"],
        cwd=str(ROOT)
    )
    status.config(text="Stopping background services...")

controls = tk.Frame(root, bg=BG)
controls.pack(pady=10)

tk.Button(
    controls,
    text="START SERVICES",
    command=start_services,
    bg="#047857",
    fg="white",
    font=("Segoe UI", 10, "bold"),
    padx=15,
    pady=8
).pack(side="left", padx=8)

tk.Button(
    controls,
    text="STOP SERVICES",
    command=stop_services,
    bg="#b91c1c",
    fg="white",
    font=("Segoe UI", 10, "bold"),
    padx=15,
    pady=8
).pack(side="left", padx=8)


def refresh():
    try:
        data = json.loads(
            STATUS.read_text(encoding="utf-8")
        )

        gpu = data.get("gpu", {})

        values = {
            "CPU": f'{data["cpu"]}%',
            "RAM": f'{data["ram"]}%',
            "Disk": f'{data["disk"]}%',
            "GPU": (
                f'{gpu["usage"]}%'
                if gpu.get("available") else "N/A"
            ),
            "GPU Temperature": (
                f'{gpu["temperature"]} °C'
                if gpu.get("available") else "N/A"
            ),
            "Internet": (
                "ONLINE" if data["internet"] else "OFFLINE"
            ),
            "Processes": str(data["processes"]),
            "Network Sent": f'{data["network_sent_mb"]} MB',
            "Network Received": f'{data["network_received_mb"]} MB'
        }

        for name, value in values.items():
            labels[name].config(text=value)

        status.config(
            text=f'Last update: {data["timestamp"]}'
        )

    except (OSError, ValueError, KeyError):
        status.config(text="Waiting for monitoring service...")

    root.after(2000, refresh)

refresh()
root.mainloop()

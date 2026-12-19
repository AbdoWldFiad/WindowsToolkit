
import sys
import time
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STOP = ROOT / "stop.flag"
DATA = ROOT / "data"
SERVICES = ROOT / "services"

PYTHON = Path(sys.executable).with_name("pythonw.exe")

if not PYTHON.exists():
    PYTHON = Path(sys.executable)

def start():
    DATA.mkdir(exist_ok=True)

    if STOP.exists():
        STOP.unlink()

    jobs = [
        SERVICES / "monitor.py",
        SERVICES / "watchdog.py",
        SERVICES / "backup.py"
    ]

    for script in jobs:
        subprocess.Popen(
            [str(PYTHON), str(script)],
            cwd=str(ROOT),
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=subprocess.CREATE_NO_WINDOW
        )

    print("Background services started.")

def stop():
    STOP.write_text("STOP", encoding="utf-8")
    print("Shutdown signal sent.")

    print("Waiting for services to finish...")
    time.sleep(3)

    print("Shutdown requested.")

def dashboard():
    script = ROOT / "dashboard" / "dashboard.py"

    subprocess.Popen(
        [sys.executable, str(script)],
        cwd=str(ROOT)
    )

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: toolkit.py start | stop | dashboard")
        sys.exit(1)

    command = sys.argv[1].lower()

    if command == "start":
        start()
    elif command == "stop":
        stop()
    elif command == "dashboard":
        dashboard()
    else:
        print("Unknown command.")


import os
import sys
import json
import time
import socket
import subprocess
import logging
from pathlib import Path
from logging.handlers import RotatingFileHandler

import psutil

from common import get_logger

logger = get_logger("monitor")

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
LOGS = ROOT / "logs"
STOP = ROOT / "stop.flag"
CONFIG = ROOT / "config.json"

DATA.mkdir(exist_ok=True)
LOGS.mkdir(exist_ok=True)

logging.basicConfig(
    handlers=[RotatingFileHandler(
        LOGS / "monitor.log",
        maxBytes=2_000_000,
        backupCount=5,
        encoding="utf-8"
    )],
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

def gpu_stats():
    try:
        result = subprocess.run(
            [
                "nvidia-smi",
                "--query-gpu=utilization.gpu,memory.used,"
                "memory.total,temperature.gpu",
                "--format=csv,noheader,nounits"
            ],
            capture_output=True,
            text=True,
            timeout=4,
            check=True
        )

        values = result.stdout.strip().split(",")

        return {
            "available": True,
            "usage": float(values[0].strip()),
            "memory_used": float(values[1].strip()),
            "memory_total": float(values[2].strip()),
            "temperature": float(values[3].strip())
        }

    except (OSError, ValueError, subprocess.SubprocessError):
        return {"available": False}

def internet_status():
    try:
        with socket.create_connection(
            ("1.1.1.1", 53), timeout=2
        ):
            return True
    except OSError:
        return False

def main():
    config = json.loads(CONFIG.read_text(encoding="utf-8"))

    if not config.get("features", {}).get("gpu_monitoring", True):
        gpu_enabled = False
    else:
        gpu_enabled = True
    
    interval = max(2, int(config.get("monitor_interval", 5)))

    logging.info("Monitor started")
    psutil.cpu_percent(interval=None)

    while not STOP.exists():
        try:
            cpu = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage(
                os.environ.get("SystemDrive", "C:\\")
            )
            net = psutil.net_io_counters()

            data = {
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                "cpu": cpu,
                "ram": memory.percent,
                "ram_used_gb": round(memory.used / 1e9, 2),
                "ram_total_gb": round(memory.total / 1e9, 2),
                "disk": disk.percent,
                "disk_free_gb": round(disk.free / 1e9, 2),
                "network_sent_mb": round(net.bytes_sent / 1e6, 2),
                "network_received_mb": round(net.bytes_recv / 1e6, 2),
                "internet": internet_status(),
                "processes": len(psutil.pids()),
                "gpu": gpu_stats() if gpu_enabled else {"available": False}
            }

            temp = DATA / "status.tmp"
            temp.write_text(
                json.dumps(data, indent=2),
                encoding="utf-8"
            )
            temp.replace(DATA / "status.json")

            logging.info(
                "CPU %.1f%% RAM %.1f%% DISK %.1f%%",
                cpu, memory.percent, disk.percent
            )

        except Exception:
            logging.exception("Monitoring failure")

        time.sleep(interval)

    logging.info("Monitor stopped")

if __name__ == "__main__":
    main()

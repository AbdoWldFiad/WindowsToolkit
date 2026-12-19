
import json
import time
import logging
from pathlib import Path
from logging.handlers import RotatingFileHandler

import psutil

ROOT = Path(__file__).resolve().parents[1]
STOP = ROOT / "stop.flag"
LOGS = ROOT / "logs"

logging.basicConfig(
    handlers=[RotatingFileHandler(
        LOGS / "watchdog.log",
        maxBytes=1_000_000,
        backupCount=3,
        encoding="utf-8"
    )],
    level=logging.INFO,
    format="%(asctime)s | %(message)s"
)

def main():
    config = json.loads(
        (ROOT / "config.json").read_text(encoding="utf-8")
    )

    settings = config["watchdog"]

    if not settings.get("enabled", False):
        logging.info("Watchdog disabled")
        return

    interval = max(5, settings.get("check_interval", 20))

    while not STOP.exists():
        for app in settings.get("applications", []):
            if not app.get("enabled", False):
                continue

            target = app["process"].lower()

            running = any(
                p.info["name"] and
                p.info["name"].lower() == target
                for p in psutil.process_iter(["name"])
            )

            logging.info(
                "%s | %s",
                app["name"],
                "RUNNING" if running else "NOT RUNNING"
            )

        time.sleep(interval)

if __name__ == "__main__":
    main()

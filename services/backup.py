
import os
import json
import time
import shutil
import logging
from pathlib import Path
from logging.handlers import RotatingFileHandler

ROOT = Path(__file__).resolve().parents[1]
STOP = ROOT / "stop.flag"
LOGS = ROOT / "logs"

logging.basicConfig(
    handlers=[RotatingFileHandler(
        LOGS / "backup.log",
        maxBytes=1_000_000,
        backupCount=3,
        encoding="utf-8"
    )],
    level=logging.INFO,
    format="%(asctime)s | %(message)s"
)

def backup(source, destination):
    source = Path(source).resolve()
    destination = Path(destination).resolve()

    if not source.is_dir():
        logging.warning("Missing source: %s", source)
        return

    if destination == source or source in destination.parents:
        logging.error("Unsafe backup destination: %s", destination)
        return

    destination.mkdir(parents=True, exist_ok=True)

    for current, dirs, files in os.walk(source):
        dirs[:] = [
            d for d in dirs
            if not (Path(current) / d).is_symlink()
        ]

        for filename in files:
            src = Path(current) / filename

            if src.is_symlink() or not src.is_file():
                continue

            relative = src.relative_to(source)
            dst = destination / relative

            try:
                dst.parent.mkdir(parents=True, exist_ok=True)

                if (
                    not dst.exists()
                    or src.stat().st_mtime_ns != dst.stat().st_mtime_ns
                    or src.stat().st_size != dst.stat().st_size
                ):
                    shutil.copy2(src, dst)

                    logging.info("Copied: %s", relative)

            except OSError:
                logging.exception("Backup failed: %s", src)


def main():
    config = json.loads(
        (ROOT / "config.json").read_text(encoding="utf-8")
    )

    features = config.get("features", {})

    if not features.get("backups", False):
        return

    destination = Path(config["backup_destination"])
    sources = config.get("backup_sources", [])

    interval = max(
        5,
        int(config.get("backup_interval_minutes", 60)) * 60
    )

    logging.info("Backup service started")

    while not STOP.exists():
        for source in sources:
            backup(source, destination / Path(source).name)

        for _ in range(interval):
            if STOP.exists():
                break
            time.sleep(1)

if __name__ == "__main__":
    main()

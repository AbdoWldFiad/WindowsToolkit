
import json
import logging
from pathlib import Path
from logging.handlers import RotatingFileHandler

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config.json"

def get_config():
    return json.loads(CONFIG.read_text(encoding="utf-8"))

def get_logger(name):
    config = get_config()
    logger = logging.getLogger(name)

    logger.setLevel(logging.INFO)
    logger.propagate = False

    if logger.handlers:
        return logger

    if config.get("features", {}).get("logging", False):
        log_dir = ROOT / "logs"
        log_dir.mkdir(exist_ok=True)

        handler = RotatingFileHandler(
            log_dir / f"{name}.log",
            maxBytes=2_000_000,
            backupCount=3,
            encoding="utf-8"
        )

        handler.setFormatter(logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        ))

        logger.addHandler(handler)

    else:
        logger.addHandler(logging.NullHandler())

    return logger

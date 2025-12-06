# modules/utils.py
import os
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
LOGS_DIR = ROOT / "logs"
OUTPUT_DIR = ROOT / "output"
MODULES_DIR = ROOT / "modules"

def ensure_dirs():
    for d in (DATA_DIR, LOGS_DIR, OUTPUT_DIR):
        d.mkdir(parents=True, exist_ok=True)

def parse_timestamp(ts_str):
    """
    Try common timestamp formats. If parsing fails, return current time.
    """
    if not ts_str:
        return datetime.now()
    fmts = [
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%dT%H:%M:%S",
        "%d-%m-%Y %H:%M:%S",
        "%d/%m/%Y %H:%M:%S",
        "%Y/%m/%d %H:%M:%S",
        "%Y-%m-%d",
    ]
    for f in fmts:
        try:
            return datetime.strptime(ts_str.strip(), f)
        except Exception:
            continue
    # fallback: now
    return datetime.now()

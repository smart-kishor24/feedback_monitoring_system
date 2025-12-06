# modules/reader.py
import csv
import re
from datetime import datetime
from .utils import DATA_DIR, parse_timestamp

def read_feedback_txt(filepath):
    """
    Expect lines like:
    2025-12-04 12:23:45 | CUST123 | This is the message...
    or
    CUST123 | This is the message...
    """
    records = []
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            # try to find timestamp pattern at start
            # split by '|' tolerant to spacing
            parts = [p.strip() for p in re.split(r"\s*\|\s*", line)]
            if len(parts) == 3:
                ts, cust, msg = parts
                ts_dt = parse_timestamp(ts)
            elif len(parts) == 2:
                cust, msg = parts
                ts_dt = datetime.now()
            else:
                # fallback: everything after first space is message
                m = re.split(r"\s+", line, maxsplit=2)
                if len(m) >= 3:
                    ts_dt = parse_timestamp(m[0] + " " + m[1])
                    cust = m[2].split()[0]
                    msg = " ".join(m[2].split()[1:])
                else:
                    ts_dt = datetime.now()
                    cust = "UNKNOWN"
                    msg = line
            records.append({"timestamp": ts_dt, "customer_id": cust, "message": msg})
    return records

def read_chat_logs(filepath):
    # reuse read_feedback_txt assumptions
    return read_feedback_txt(filepath)

def read_email_feedback_csv(filepath):
    """
    Expect CSV with headers that include at least:
    timestamp, customer_id, message  (case-insensitive)
    """
    records = []
    with open(filepath, newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            ts = row.get("timestamp") or row.get("time") or row.get("date")
            cust = row.get("customer_id") or row.get("customer") or row.get("customerId") or row.get("from") or "UNKNOWN"
            msg = row.get("message") or row.get("body") or row.get("content") or ""
            ts_dt = parse_timestamp(ts)
            records.append({"timestamp": ts_dt, "customer_id": cust.strip(), "message": msg.strip()})
    return records

def load_all_feedback():
    """
    Load from data/feedback_today.txt, data/chat_logs.txt, data/email_feedback.csv
    Combine and return list of dicts sorted by timestamp.
    """
    records = []
    try:
        records += read_feedback_txt(DATA_DIR / "feedback_today.txt").copy()
    except FileNotFoundError:
        pass
    try:
        records += read_chat_logs(DATA_DIR / "chat_logs.txt").copy()
    except FileNotFoundError:
        pass
    try:
        records += read_email_feedback_csv(DATA_DIR / "email_feedback.csv").copy()
    except FileNotFoundError:
        pass

    # ensure timestamp type uniform and sort
    records_sorted = sorted(records, key=lambda r: r["timestamp"])
    return records_sorted

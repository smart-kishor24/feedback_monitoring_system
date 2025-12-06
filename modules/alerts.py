# modules/alerts.py
import logging
from collections import defaultdict, Counter
from .utils import LOGS_DIR
from datetime import datetime

NEGATIVE_ALERTS_FILE = LOGS_DIR / "negative_alerts.log"

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(NEGATIVE_ALERTS_FILE, encoding="utf-8"),
            logging.StreamHandler()
        ]
    )

def generate_alerts(records):
    """
    For each negative message, log it. If same customer has >1 negative messages today -> mark URGENT.
    Returns list of alert dicts.
    """
    setup_logging()
    alerts = []
    # count negative messages per customer in this set
    neg_by_customer = Counter([r["customer_id"] for r in records if r.get("sentiment_score") == -1])
    for r in records:
        if r.get("sentiment_score") == -1:
            cust = r["customer_id"]
            urgent = neg_by_customer[cust] > 1
            alert = {
                "timestamp": r["timestamp"],
                "customer_id": cust,
                "message": r["message"],
                "category": r.get("category", "Unknown"),
                "urgent": urgent
            }
            # log with clear format
            lvl = "URGENT" if urgent else "ALERT"
            logging.warning(f"{lvl} | {cust} | {r.get('category','Unknown')} | {r['message']}")
            alerts.append(alert)
    return alerts

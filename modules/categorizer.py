# modules/categorizer.py
import re
from collections import Counter

CATEGORY_KEYWORDS = {
    "Service Issue": ["service", "support", "representative", "agent", "customer service", "rude", "supportive"],
    "Delivery Delay": ["delay", "delayed", "late", "delivery", "not delivered", "tracking"],
    "Billing Problem": ["bill", "billing", "charged", "refund", "invoice", "payment", "overcharged"],
    "App/Website Issue": ["app", "website", "login", "crash", "error", "bug", "not working", "slow"],
    "General Appreciation": ["thank", "thanks", "appreciate", "great", "love", "good job"]
}

def categorize_message(message):
    t = message.lower()
    scores = {}
    for cat, kwlist in CATEGORY_KEYWORDS.items():
        hits = sum(1 for kw in kwlist if kw in t)
        if hits:
            scores[cat] = hits
    if scores:
        # return category with max hits
        chosen = max(scores.items(), key=lambda x: x[1])[0]
        return chosen
    return "Other"

def categorize_records(records):
    for r in records:
        r["category"] = categorize_message(r["message"])
    return records

# modules/dashboard.py
from collections import Counter
from datetime import datetime

def create_console_dashboard(records, alerts):
    counts = Counter(r["sentiment_type"] for r in records)
    categories = Counter(r.get("category","Other") for r in records)
    num_alerts = len(alerts)

    print("\n" + "="*40)
    print(f"Feedback Dashboard - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*40)
    print(f"Positive: {counts.get('Positive',0)} | Neutral: {counts.get('Neutral',0)} | Negative: {counts.get('Negative',0)}")
    print("\nCategory distribution:")
    for cat, cnt in categories.most_common():
        print(f" - {cat}: {cnt}")
    print(f"\nAlerts triggered today: {num_alerts}")
    print("="*40 + "\n")

# modules/report.py
from collections import Counter, defaultdict
from .utils import OUTPUT_DIR
from datetime import datetime
import os

REPORT_FILE = OUTPUT_DIR / "daily_feedback_report.txt"

def build_daily_report(records, alerts):
    total = len(records)
    counts = Counter(r["sentiment_type"] for r in records)
    categories = Counter(r.get("category", "Other") for r in records)
    # top customer complaints: by number of negative messages
    negs = [r for r in records if r.get("sentiment_score") == -1]
    top_customers = Counter(r["customer_id"] for r in negs).most_common(10)

    # sample comments (take up to 5 negative and 5 positive)
    sample_neg = [r["message"] for r in negs[:5]]
    sample_pos = [r["message"] for r in records if r.get("sentiment_score") == 1][:5]

    # simple suggestions generator (system-generated) based on most common category
    most_common_category = categories.most_common(1)[0][0] if categories else "N/A"
    suggestions = generate_suggestions(most_common_category)

    # write text report
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write(f"Daily Feedback Report - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 60 + "\n")
        f.write(f"Total feedback processed: {total}\n")
        f.write(f"Positive: {counts.get('Positive',0)}\n")
        f.write(f"Neutral: {counts.get('Neutral',0)}\n")
        f.write(f"Negative: {counts.get('Negative',0)}\n\n")

        f.write("Complaint category distribution:\n")
        for cat, cnt in categories.most_common():
            f.write(f" - {cat}: {cnt}\n")
        f.write("\n")

        f.write("Most common complaint category: " + (most_common_category or "N/A") + "\n\n")

        f.write("Top customer complaints (by negative count):\n")
        for cust, cnt in top_customers:
            f.write(f" - {cust}: {cnt}\n")
        f.write("\n")

        f.write("Sample Negative Comments:\n")
        for s in sample_neg:
            f.write(" - " + s + "\n")
        f.write("\n")

        f.write("Sample Positive Comments:\n")
        for s in sample_pos:
            f.write(" - " + s + "\n")
        f.write("\n")

        f.write("System generated suggestions:\n")
        for s in suggestions:
            f.write(" - " + s + "\n")
    return REPORT_FILE

def generate_suggestions(most_common_category):
    # Simple rule-based suggestions
    mapping = {
        "Service Issue": [
            "Provide refresher training for support agents.",
            "Implement standard response templates and follow-up checklists."
        ],
        "Delivery Delay": [
            "Review logistics SLA and communicate expected delays proactively.",
            "Add tracking/ETA updates in customer notifications."
        ],
        "Billing Problem": [
            "Audit recent billing flows for common mischarges.",
            "Add clearer invoice breakdowns and an easy refund flow."
        ],
        "App/Website Issue": [
            "Prioritize bug fixes for the most frequent errors.",
            "Add improved client-side error messages and retry logic."
        ],
        "General Appreciation": [
            "Share praise with the team and thank customers for the feedback."
        ],
        "Other": [
            "Collect more info from customers to classify properly.",
            "Consider a short follow-up survey for unclear feedback."
        ]
    }
    return mapping.get(most_common_category, mapping["Other"])

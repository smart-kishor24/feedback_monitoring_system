# main.py
from modules.utils import ensure_dirs
from modules.reader import load_all_feedback
from modules.analyzer import analyze_records
from modules.categorizer import categorize_records
from modules.alerts import generate_alerts
from modules.report import build_daily_report
from modules.dashboard import create_console_dashboard

def run_pipeline():
    ensure_dirs()
    print("Loading feedback...")
    records = load_all_feedback()
    if not records:
        print("No records found in data/*. Exiting.")
        return

    print(f"Records loaded: {len(records)}")
    # analyze
    records = analyze_records(records)
    records = categorize_records(records)

    # alerts
    alerts = generate_alerts(records)

    # report
    report_path = build_daily_report(records, alerts)
    print(f"Daily report generated at: {report_path}")

    # console dashboard
    create_console_dashboard(records, alerts)

if __name__ == "__main__":
    run_pipeline()

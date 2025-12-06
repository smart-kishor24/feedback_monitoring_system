# Real-Time Customer Feedback Analyzer & Sentiment Monitoring Automation

A Python-based automated system to ingest customer feedback, perform rule-based sentiment scoring, categorize service issues, trigger alerts for negative comments, and generate a daily summary report.

## Features
- Multi-source feedback ingestion: text files and CSV
- Rule-based sentiment analysis (no ML)
- Service issue categorization
- Negative feedback alerting with urgency for repeated complaints
- Daily summary report generation
- Console dashboard with key metrics
- Structured logs and outputs

## Folder Structure
```
feedback_monitoring_system/
│── data/                     # Input files (feedback_today.txt, chat_logs.txt, email_feedback.csv)
│── logs/                     # Logs (application.log, negative_alerts.log)
│── output/                   # Reports (daily_feedback_report.txt)
│── modules/                  # Python modules
│   │── reader.py             # Data ingestion
│   │── sentiment.py          # Rule-based sentiment scoring
│   │── categorize.py         # Feedback categorization
│   │── alerts.py             # Negative alert handling
│   │── report.py             # Daily report generation
│   │── dashboard.py          # Console dashboard rendering
│   │── utils.py              # Common helpers (parsing, formatting)
│── main.py                   # Entry point
│── requirements.txt          # Dependencies
│── README.md                 # Project documentation
```

## Data Sources
Place the following files in `data/`:
- `feedback_today.txt` — plain text lines
- `chat_logs.txt` — plain text lines
- `email_feedback.csv` — CSV with header

Each entry must include:
- timestamp (ISO 8601 or `YYYY-MM-DD HH:MM:SS`)
- customer_id (string or numeric)
- message (string)

Example formats:
- Text: `2025-12-06 10:05:12 | CUST123 | Delivery was late again`
- CSV: `timestamp,customer_id,message`

## Rule-Based Sentiment
- Positive keywords: ["great", "good", "excellent", "fast", "helpful", "love", "thank you"]
- Neutral keywords: ["okay", "average", "fine", "normal", "standard"]
- Negative keywords: ["bad", "poor", "late", "delay", "broken", "not working", "refund", "angry", "terrible"]

Scoring:
- +1 → Positive
- 0 → Neutral (or mixed/none)
- –1 → Negative

## Categorization
Categories (keyword-driven):
- Service Issue → ["support", "service", "agent", "rude", "unhelpful"]
- Delivery Delay → ["delay", "late", "shipping", "arrival", "courier"]
- Billing Problem → ["charge", "billing", "refund", "invoice", "payment"]
- App/Website Issue → ["app", "website", "login", "bug", "error", "crash"]
- General Appreciation → ["thank", "great", "awesome", "love", "appreciate"]

Fallback: If none match, classify as "Service Issue" or "General" per rule.

## Negative Feedback Alerts
- Log each negative message to `logs/negative_alerts.log`
- If the same `customer_id` posts repeated complaints in a day, mark as `URGENT`
- Include timestamp, customer_id, category, and message snippet

## Daily Summary Report
File: `output/daily_feedback_report.txt`
Must include:
- Counts of Positive / Neutral / Negative
- Most common complaint category
- Top customer complaints (by frequency)
- Sample comments (representative snippets)
- System-generated suggestions for improvement

## Console Dashboard
Displays:
- Positive / Neutral / Negative counts
- Complaint category distribution
- Number of alerts triggered today

Example (text-only):
- Sentiment: +25 / 12 / 8
- Categories: Delivery(6), Billing(5), Service(7), App(4), Appreciation(23)
- Alerts today: 8 (URGENT: 3)

## Setup
1. Python 3.10+
2. Create folders:
    - `data/`, `logs/`, `output/`, `modules/`
3. Install dependencies:
    ```
    pip install -r requirements.txt
    ```
    Requirements:
    - csv (stdlib)
    - datetime (stdlib)
    - logging (stdlib)
    - collections (stdlib)
    - re (stdlib)

## Usage
1. Add sample input files to `data/`:
    - `feedback_today.txt`, `chat_logs.txt`, `email_feedback.csv`
2. Run:
    ```
    python main.py
    ```
3. Check outputs:
    - `logs/application.log`
    - `logs/negative_alerts.log`
    - `output/daily_feedback_report.txt`

## Module Responsibilities
- reader.py
  - Load and normalize records from text and CSV
  - Validate fields, parse timestamps
- sentiment.py
  - Tokenize, normalize text
  - Count keyword matches, assign score and type
- categorize.py
  - Map messages to categories via keyword sets and priority rules
- alerts.py
  - Track negative messages per customer
  - Write alert entries and mark URGENT for repeats
- report.py
  - Aggregate counts, top categories/customers
  - Select sample comments, generate suggestions
- dashboard.py
  - Print concise metrics to console
- utils.py
  - Common regex, cleaning, safe file I/O, de-duplication

## Sample Input Files
- feedback_today.txt
  ```
  2025-12-06 09:10:00 | CUST001 | The delivery was late and support didn't help
  2025-12-06 09:15:22 | CUST002 | Great service, thank you!
  ```
- chat_logs.txt
  ```
  2025-12-06 10:05:12 | CUST003 | App keeps crashing, not working
  ```
- email_feedback.csv
  ```
  timestamp,customer_id,message
  2025-12-06 11:00:00,CUST001,Still waiting for my order, delay again
  ```

## Suggestions Logic (examples)
- Delivery delays rising → suggest contacting courier and updating ETA notifications
- Billing complaints increasing → suggest audit of refund workflows and clearer invoices
- App issues trending → suggest hotfix and in-app status banner

## Logging
- `application.log` → info, warnings, errors
- `negative_alerts.log` → structured alert entries
- Rotating or daily rollover recommended

## GitHub Submission
Include:
- Repository with full code and README
- Sample input files in `data/`
- Final `output/daily_feedback_report.txt`
- 2–3 minute demo video (project overview, run-through, outputs)

## Next Steps
- Add unit tests for sentiment and categorization
- Add config file for keywords and thresholds
- Optional: extend to JSON/DB sources
- Optional: export dashboard metrics to CSV

## License
MIT or your preference.

"""Daily job entry point. Configure Windows Task Scheduler for 08:00 IST."""
from datetime import datetime
import time
import schedule
from config import DATA_DIR, REPORTS_DIR
from src.data_collector import normalize
from src.standings_analysis import analyse_standings
from src.pdf_report import create_pdf_report
from src.gmail_service import send_report

def daily_job():
    source = DATA_DIR / "latest_standings.csv"
    if not source.exists():
        print("No latest_standings.csv found. Add a verified CSV snapshot first.")
        return
    import pandas as pd
    analysis = analyse_standings(pd.read_csv(source))
    report = create_pdf_report(analysis, "Scheduled report. Generate Ollama commentary from the dashboard when available.")
    if __import__("config").GMAIL_RECIPIENTS:
        send_report(report)

if __name__ == "__main__":
    schedule.every().day.at("08:00").do(daily_job)
    print("Scheduler running; use Windows Task Scheduler for reliable startup.")
    while True:
        schedule.run_pending()
        time.sleep(30)

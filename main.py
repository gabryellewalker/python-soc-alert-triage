import json
from pathlib import Path

from triage_rules import score_alert
from reporting import build_report

ALERT_FILE = Path("sample_alerts.json")
REPORT_FILE = Path("soc_triage_report.txt")


def main():
    if not ALERT_FILE.exists():
        print(f"Alert file not found: {ALERT_FILE}")
        return

    alerts = json.loads(ALERT_FILE.read_text(encoding="utf-8"))
    results = [score_alert(alert) for alert in alerts]
    report = build_report(alerts, results)

    REPORT_FILE.write_text(report, encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()

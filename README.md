# Python SOC Alert Triage

## Project Overview
This independent cybersecurity portfolio project simulates a small Security Operations Center (SOC) alert-triage workflow using Python.

The project reviews fictional alerts, applies rule-based severity logic, assigns a recommended analyst action, and generates a summary report. It is intentionally organized across multiple Python files to demonstrate a more structured project design than a single-script exercise.

## Skills Demonstrated
- Python project organization
- SOC alert triage
- Incident prioritization
- Rule-based detection logic
- JSON parsing
- Modular programming
- Security automation
- Analyst reporting
- Defensive cybersecurity workflows

## Project Structure

- `main.py` — Runs the triage workflow
- `triage_rules.py` — Contains alert scoring and severity logic
- `reporting.py` — Builds the analyst report
- `sample_alerts.json` — Fictional SOC alerts
- `soc_triage_report.txt` — Example generated report
- `requirements.txt` — Dependency notes

## Triage Factors
The project considers:
- Alert category
- Number of affected assets
- Privileged account involvement
- Sensitive-data exposure
- Whether the activity is ongoing
- Whether the alert is associated with known suspicious indicators

## Recommended Actions
Alerts are assigned one of these general actions:
- Monitor
- Investigate
- Escalate
- Immediate coordinated response

## Run the Project

```bash
python3 main.py
```

## Cybersecurity Relevance
SOC analysts must quickly determine which alerts require immediate attention and which can be monitored or investigated through normal workflows. Consistent triage helps teams prioritize limited resources and reduce response delays.

This project demonstrates a simplified SOC workflow for educational and professional portfolio purposes.

## Portfolio Note
All alerts, hosts, usernames, and indicators are fictional. This project does not connect to a live SIEM or production environment.

## Future Improvements
- CSV and JSON report export
- MITRE ATT&CK technique mapping
- SLA timers
- Analyst assignment fields
- Alert deduplication
- Dashboard visualization
- SIEM API integration in an authorized lab environment

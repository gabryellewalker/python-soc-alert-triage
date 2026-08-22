def build_report(alerts, results):
    lines = [
        "PYTHON SOC ALERT TRIAGE REPORT",
        "=" * 40,
        "",
        f"Alerts reviewed: {len(alerts)}",
        "",
    ]

    counts = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}

    for alert, result in zip(alerts, results):
        counts[result["severity"]] += 1

        lines.append(f"Alert ID: {alert.get('id', 'Unknown')}")
        lines.append(f"Category: {alert.get('category', 'Unknown')}")
        lines.append(f"Severity: {result['severity']}")
        lines.append(f"Score: {result['score']}")
        lines.append(f"Recommended Action: {result['action']}")
        lines.append("Reasoning:")
        for reason in result["reasons"]:
            lines.append(f"  - {reason}")
        lines.append("-" * 40)

    lines.extend([
        "",
        "Severity Summary",
        "-" * 40,
        f"CRITICAL: {counts['CRITICAL']}",
        f"HIGH:     {counts['HIGH']}",
        f"MEDIUM:   {counts['MEDIUM']}",
        f"LOW:      {counts['LOW']}",
        "",
        "Analyst note: This simplified triage model supports prioritization. "
        "Final severity and response decisions should consider organizational context, "
        "evidence quality, asset criticality, and established incident-response procedures."
    ])

    return "\n".join(lines)

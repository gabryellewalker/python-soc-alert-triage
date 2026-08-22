CATEGORY_SCORES = {
    "phishing": 2,
    "malware": 3,
    "suspicious_login": 2,
    "privilege_escalation": 4,
    "data_exfiltration": 5,
    "ransomware": 5,
}

def score_alert(alert):
    score = CATEGORY_SCORES.get(alert.get("category", ""), 1)
    reasons = [f"Base score for category: {alert.get('category', 'unknown')}."]

    if alert.get("privileged_account"):
        score += 3
        reasons.append("Privileged account involved.")

    if alert.get("sensitive_data"):
        score += 3
        reasons.append("Sensitive data may be affected.")

    affected_assets = int(alert.get("affected_assets", 0))
    if affected_assets >= 10:
        score += 3
        reasons.append("Ten or more assets affected.")
    elif affected_assets >= 2:
        score += 2
        reasons.append("Multiple assets affected.")
    elif affected_assets == 1:
        score += 1
        reasons.append("One asset affected.")

    if alert.get("ongoing"):
        score += 2
        reasons.append("Activity is ongoing.")

    if alert.get("known_indicator_match"):
        score += 2
        reasons.append("Known suspicious indicator match.")

    if score >= 12:
        severity = "CRITICAL"
        action = "Immediate coordinated response"
    elif score >= 8:
        severity = "HIGH"
        action = "Escalate"
    elif score >= 4:
        severity = "MEDIUM"
        action = "Investigate"
    else:
        severity = "LOW"
        action = "Monitor"

    return {
        "score": score,
        "severity": severity,
        "action": action,
        "reasons": reasons,
    }

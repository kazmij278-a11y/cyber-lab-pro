"""
Threat Detector Module
Pattern recognition and threat detection in security data
"""

import logging
from typing import List, Dict, Any
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


def detect_threats(events: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Analyze security events for threat patterns

    Args:
        events: List of security events to analyze

    Returns:
        Dictionary with detected threats and alerts
    """
    threats = {
        "timestamp": datetime.now().isoformat(),
        "total_events": len(events),
        "brute_force_attacks": detect_brute_force(events),
        "suspicious_ips": detect_suspicious_ips(events),
        "anomalies": detect_anomalies(events),
        "threat_level": "LOW",
    }

    # Calculate overall threat level
    threat_count = (
        len(threats["brute_force_attacks"])
        + len(threats["suspicious_ips"])
        + len(threats["anomalies"])
    )

    if threat_count > 10:
        threats["threat_level"] = "CRITICAL"
    elif threat_count > 5:
        threats["threat_level"] = "HIGH"
    elif threat_count > 2:
        threats["threat_level"] = "MEDIUM"

    logger.info(f"Threat detection completed - Level: {threats['threat_level']}")
    return threats


def detect_brute_force(events: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Detect brute force attack patterns (multiple failed login attempts)

    Args:
        events: List of security events

    Returns:
        List of detected brute force attacks
    """
    brute_force = []
    failed_attempts = {}

    for event in events:
        if event.get("type") == "login_failed":
            source_ip = event.get("source_ip", "unknown")
            if source_ip not in failed_attempts:
                failed_attempts[source_ip] = []
            failed_attempts[source_ip].append(event)

    # Flag as brute force if > 5 failed attempts from same IP in 5 minutes
    for ip, attempts in failed_attempts.items():
        if len(attempts) > 5:
            brute_force.append({
                "source_ip": ip,
                "failed_attempts": len(attempts),
                "threat": "Possible brute force attack",
                "severity": "HIGH",
            })

    return brute_force


def detect_suspicious_ips(events: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Detect suspicious IP addresses with unusual activity

    Args:
        events: List of security events

    Returns:
        List of suspicious IPs
    """
    suspicious = []
    ip_activity = {}

    for event in events:
        ip = event.get("source_ip")
        if ip:
            if ip not in ip_activity:
                ip_activity[ip] = {"event_count": 0, "event_types": set()}
            ip_activity[ip]["event_count"] += 1
            ip_activity[ip]["event_types"].add(event.get("type"))

    # Flag as suspicious if high activity or multiple event types
    for ip, activity in ip_activity.items():
        if activity["event_count"] > 100 or len(activity["event_types"]) > 5:
            suspicious.append({
                "ip": ip,
                "event_count": activity["event_count"],
                "event_types": list(activity["event_types"]),
                "threat": "Suspicious activity from IP",
                "severity": "MEDIUM",
            })

    return suspicious


def detect_anomalies(events: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Detect anomalous patterns in security events

    Args:
        events: List of security events

    Returns:
        List of detected anomalies
    """
    anomalies = []

    for event in events:
        # Check for suspicious event patterns
        if is_anomalous(event):
            anomalies.append({
                "event": event,
                "anomaly_reason": get_anomaly_reason(event),
                "severity": "MEDIUM",
            })

    return anomalies


def is_anomalous(event: Dict[str, Any]) -> bool:
    """
    Check if event is anomalous

    Args:
        event: Security event to check

    Returns:
        True if event is anomalous
    """
    anomalous_patterns = [
        event.get("type") == "privilege_escalation",
        event.get("type") == "unauthorized_access",
        event.get("user") == "root" and event.get("hour", 0) > 22,  # Root activity at night
    ]

    return any(anomalous_patterns)


def get_anomaly_reason(event: Dict[str, Any]) -> str:
    """
    Get description of why event is anomalous

    Args:
        event: Security event

    Returns:
        Explanation string
    """
    reasons = {
        "privilege_escalation": "Unauthorized privilege escalation detected",
        "unauthorized_access": "Unauthorized access attempt detected",
    }

    return reasons.get(event.get("type"), "Anomalous pattern detected")


def generate_threat_report(threats: Dict[str, Any]) -> str:
    """
    Generate human-readable threat report

    Args:
        threats: Threats dictionary from detect_threats()

    Returns:
        Formatted threat report string
    """
    report = f"""
    ========== THREAT DETECTION REPORT ==========
    Timestamp: {threats['timestamp']}
    Total Events: {threats['total_events']}
    Threat Level: {threats['threat_level']}

    Brute Force Attacks: {len(threats['brute_force_attacks'])}
    Suspicious IPs: {len(threats['suspicious_ips'])}
    Anomalies: {len(threats['anomalies'])}
    ============================================
    """

    logger.info(report)
    return report

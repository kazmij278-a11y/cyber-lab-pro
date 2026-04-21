"""
Vulnerability Simulator Module
Creates safe dummy vulnerabilities for training purposes
Educational use only - no actual exploits
"""

import json
import logging
from datetime import datetime
from typing import List, Dict, Any

logger = logging.getLogger(__name__)


def simulate_vulnerability(vuln_type: str) -> Dict[str, Any]:
    """
    Generate simulated vulnerability data for training

    Args:
        vuln_type: Type of vulnerability to simulate
                   (sql_injection, xss, weak_password, open_port, etc.)

    Returns:
        Vulnerability simulation data
    """
    simulations = {
        "sql_injection": create_sql_injection_sim,
        "xss": create_xss_sim,
        "weak_password": create_weak_password_sim,
        "open_port": create_open_port_sim,
        "outdated_software": create_outdated_software_sim,
    }

    if vuln_type not in simulations:
        logger.warning(f"Unknown vulnerability type: {vuln_type}")
        return {"error": f"Unknown vulnerability type: {vuln_type}"}

    try:
        result = simulations[vuln_type]()
        logger.info(f"Simulated vulnerability: {vuln_type}")
        return result
    except Exception as e:
        logger.error(f"Error simulating vulnerability: {e}")
        return {"error": str(e)}


def create_sql_injection_sim() -> Dict[str, Any]:
    """Create SQL injection vulnerability simulation"""
    return {
        "type": "SQL Injection",
        "severity": "CRITICAL",
        "cve": "CVE-2024-XXXX",
        "description": "User input not properly sanitized in login form",
        "vulnerable_code": "SELECT * FROM users WHERE username='" + "user_input" + "'",
        "attack_payload": "' OR '1'='1",
        "remediation": "Use parameterized queries or prepared statements",
        "timestamp": datetime.now().isoformat(),
    }


def create_xss_sim() -> Dict[str, Any]:
    """Create XSS vulnerability simulation"""
    return {
        "type": "Cross-Site Scripting (XSS)",
        "severity": "HIGH",
        "cve": "CVE-2024-YYYY",
        "description": "User input reflected in HTML without sanitization",
        "vulnerable_code": "<h1>" + "user_message" + "</h1>",
        "attack_payload": "<script>alert('XSS')</script>",
        "remediation": "HTML encode user input before rendering",
        "timestamp": datetime.now().isoformat(),
    }


def create_weak_password_sim() -> Dict[str, Any]:
    """Create weak password vulnerability simulation"""
    return {
        "type": "Weak Password Policy",
        "severity": "MEDIUM",
        "description": "System allows weak passwords (< 8 chars)",
        "weak_example": "pass123",
        "strong_example": "P@ssw0rd!Secure#2024",
        "policy_recommendation": "Minimum 12 characters with uppercase, lowercase, numbers, special chars",
        "timestamp": datetime.now().isoformat(),
    }


def create_open_port_sim() -> Dict[str, Any]:
    """Create open port vulnerability simulation"""
    return {
        "type": "Unnecessary Open Port",
        "severity": "MEDIUM",
        "port": 23,
        "service": "Telnet",
        "description": "Telnet (port 23) is open but should use SSH (port 22)",
        "risk": "Telnet transmits credentials in plaintext",
        "remediation": "Disable Telnet, use SSH instead",
        "timestamp": datetime.now().isoformat(),
    }


def create_outdated_software_sim() -> Dict[str, Any]:
    """Create outdated software vulnerability simulation"""
    return {
        "type": "Outdated Software",
        "severity": "HIGH",
        "software": "Apache 2.2.15",
        "current_version": "Apache 2.4.58",
        "description": "Running outdated version with known vulnerabilities",
        "known_cves": ["CVE-2021-XXXX", "CVE-2022-YYYY", "CVE-2023-ZZZZ"],
        "remediation": "Update to latest stable version",
        "timestamp": datetime.now().isoformat(),
    }


def get_all_simulations() -> List[Dict[str, Any]]:
    """
    Get list of all available vulnerability simulations

    Returns:
        List of simulation metadata
    """
    return [
        {
            "type": "sql_injection",
            "name": "SQL Injection",
            "severity": "CRITICAL",
            "description": "Database query injection attack simulation",
        },
        {
            "type": "xss",
            "name": "Cross-Site Scripting",
            "severity": "HIGH",
            "description": "Web application XSS attack simulation",
        },
        {
            "type": "weak_password",
            "name": "Weak Password Policy",
            "severity": "MEDIUM",
            "description": "Weak password policy simulation",
        },
        {
            "type": "open_port",
            "name": "Open Port Risk",
            "severity": "MEDIUM",
            "description": "Unnecessary open service port simulation",
        },
        {
            "type": "outdated_software",
            "name": "Outdated Software",
            "severity": "HIGH",
            "description": "Outdated vulnerable software simulation",
        },
    ]

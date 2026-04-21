"""
Validators Module
Input validation and sanitization for security
"""

import re
import logging
from typing import List, Any

logger = logging.getLogger(__name__)


def validate_ip(ip: str) -> bool:
    """
    Validate IP address format

    Args:
        ip: IP address string to validate

    Returns:
        True if valid IP format, False otherwise
    """
    # Simple IPv4 validation
    ip_pattern = r"^(\d{1,3}\.){3}\d{1,3}$"
    if not re.match(ip_pattern, ip):
        return False

    # Check each octet is 0-255
    octets = ip.split(".")
    return all(0 <= int(octet) <= 255 for octet in octets)


def validate_port_range(ports: List[int]) -> bool:
    """
    Validate port numbers are in valid range (1-65535)

    Args:
        ports: List of port numbers to validate

    Returns:
        True if all ports valid, False otherwise
    """
    if not isinstance(ports, list):
        return False

    return all(isinstance(p, int) and 1 <= p <= 65535 for p in ports)


def validate_subnet(subnet: str) -> bool:
    """
    Validate subnet in CIDR notation

    Args:
        subnet: Subnet string (e.g., "192.168.1.0/24")

    Returns:
        True if valid subnet format, False otherwise
    """
    try:
        import ipaddress
        ipaddress.ip_network(subnet, strict=False)
        return True
    except ValueError:
        return False


def sanitize_string(input_str: str, max_length: int = 1000) -> str:
    """
    Sanitize user input string to prevent injection attacks

    Args:
        input_str: String to sanitize
        max_length: Maximum allowed length

    Returns:
        Sanitized string
    """
    if not isinstance(input_str, str):
        return ""

    # Remove null bytes
    input_str = input_str.replace("\x00", "")

    # Limit length
    input_str = input_str[:max_length]

    # Remove potentially dangerous characters
    dangerous_chars = ['<', '>', '"', "'", '&', ';', '|', '$', '`']
    for char in dangerous_chars:
        input_str = input_str.replace(char, "")

    return input_str.strip()


def validate_file_path(file_path: str) -> bool:
    """
    Validate file path to prevent directory traversal

    Args:
        file_path: File path to validate

    Returns:
        True if path is safe, False if contains traversal attempts
    """
    # Prevent directory traversal attacks
    if ".." in file_path or file_path.startswith("/"):
        return False

    return True


def sanitize_log_message(message: str) -> str:
    """
    Sanitize log message for security

    Args:
        message: Log message to sanitize

    Returns:
        Sanitized message safe for logging
    """
    # Remove sensitive patterns (passwords, tokens, etc.)
    message = re.sub(r"password['\"]?\s*[:=]\s*['\"]?[^'\"]*['\"]?", "password=***", message, flags=re.IGNORECASE)
    message = re.sub(r"token['\"]?\s*[:=]\s*['\"]?[^'\"]*['\"]?", "token=***", message, flags=re.IGNORECASE)
    message = re.sub(r"key['\"]?\s*[:=]\s*['\"]?[^'\"]*['\"]?", "key=***", message, flags=re.IGNORECASE)

    return message

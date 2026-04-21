"""
Port Scanner Module
Safe TCP port scanning with timeout protection
Lab environment only - localhost/authorized IPs only
"""

import socket
import logging
from typing import List, Dict, Any
from concurrent.futures import ThreadPoolExecutor, as_completed
from cyber_lab.utils.validators import validate_ip, validate_port_range
from cyber_lab.utils.config import get_config

logger = logging.getLogger(__name__)
CONFIG = get_config()


def scan_ports(target_ip: str, ports: List[int], timeout: int = 5) -> Dict[str, Any]:
    """
    Scan TCP ports on target IP with timeout protection

    Args:
        target_ip: IP address to scan (must be localhost or whitelisted)
        ports: List of ports to scan
        timeout: Socket timeout in seconds (max 5)

    Returns:
        Dictionary with scan results
    """
    # Security: Validate IP is allowed
    if not validate_ip(target_ip):
        logger.warning(f"Invalid IP format: {target_ip}")
        return {"error": "Invalid IP address", "target": target_ip}

    if not CONFIG["allow_external_scan"] and target_ip != "127.0.0.1":
        logger.warning(f"External scan blocked: {target_ip}")
        return {"error": "External scanning disabled in lab mode", "target": target_ip}

    # Security: Validate ports
    if not validate_port_range(ports):
        logger.warning(f"Invalid port range: {ports}")
        return {"error": "Invalid port range", "target": target_ip}

    # Security: Enforce timeout limit
    timeout = min(timeout, CONFIG["max_socket_timeout"])

    results = {
        "target": target_ip,
        "open_ports": [],
        "closed_ports": [],
        "timeout": timeout,
    }

    try:
        with ThreadPoolExecutor(max_workers=10) as executor:
            futures = {
                executor.submit(check_port, target_ip, port, timeout): port
                for port in ports
            }

            for future in as_completed(futures):
                port = futures[future]
                try:
                    is_open = future.result()
                    if is_open:
                        results["open_ports"].append(port)
                    else:
                        results["closed_ports"].append(port)
                except Exception as e:
                    logger.error(f"Error scanning port {port}: {e}")
                    results["closed_ports"].append(port)

        logger.info(f"Port scan completed: {target_ip} - Open: {len(results['open_ports'])}")
        return results

    except Exception as e:
        logger.error(f"Port scan error for {target_ip}: {e}")
        return {"error": str(e), "target": target_ip}


def check_port(host: str, port: int, timeout: int = 5) -> bool:
    """
    Check if a single port is open using TCP connection

    Args:
        host: Target hostname or IP
        port: Port number to check
        timeout: Connection timeout in seconds

    Returns:
        True if port is open, False otherwise
    """
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        result = sock.connect_ex((host, port))
        return result == 0
    except socket.timeout:
        return False
    except Exception as e:
        logger.debug(f"Port check error {host}:{port} - {e}")
        return False
    finally:
        sock.close()


def scan_common_ports(target_ip: str) -> Dict[str, Any]:
    """
    Scan common services ports (22, 80, 443, 3306, 5432, 8080, etc.)

    Args:
        target_ip: IP to scan

    Returns:
        Dictionary with scan results
    """
    common_ports = [
        22,    # SSH
        80,    # HTTP
        443,   # HTTPS
        3306,  # MySQL
        5432,  # PostgreSQL
        8080,  # Alt HTTP
        5000,  # Flask/Dev
        3000,  # Node.js
    ]

    return scan_ports(target_ip, common_ports)

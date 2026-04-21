"""
Network Scanner Module
Safe network scanning in lab environment
Discovers hosts on local network (lab-only)
"""

import subprocess
import logging
import re
from typing import List, Dict, Any
from cyber_lab.utils.validators import validate_subnet
from cyber_lab.utils.config import get_config

logger = logging.getLogger(__name__)
CONFIG = get_config()


def scan_network(subnet: str) -> Dict[str, Any]:
    """
    Discover active hosts on a subnet using ping sweep
    Lab environment only - localhost or lab subnet only

    Args:
        subnet: Network subnet in CIDR notation (e.g., "192.168.1.0/24")

    Returns:
        Dictionary with discovered hosts
    """
    if not validate_subnet(subnet):
        logger.warning(f"Invalid subnet: {subnet}")
        return {"error": "Invalid subnet format"}

    # Security: Only allow lab subnet
    if not is_lab_subnet(subnet):
        logger.warning(f"Non-lab subnet blocked: {subnet}")
        return {"error": "Only lab subnets allowed"}

    results = {
        "subnet": subnet,
        "active_hosts": [],
        "scan_method": "ping_sweep",
    }

    try:
        # Generate IP range from subnet
        ips = generate_ip_range(subnet)

        for ip in ips:
            if is_host_up(ip):
                results["active_hosts"].append(ip)
                logger.debug(f"Active host discovered: {ip}")

        logger.info(f"Network scan completed: {subnet} - Found {len(results['active_hosts'])} hosts")
        return results

    except Exception as e:
        logger.error(f"Network scan error: {e}")
        return {"error": str(e), "subnet": subnet}


def is_host_up(ip: str) -> bool:
    """
    Check if host is reachable using ICMP ping

    Args:
        ip: IP address to ping

    Returns:
        True if host responds to ping, False otherwise
    """
    try:
        # Use ping with timeout
        result = subprocess.run(
            ["ping", "-c", "1", "-W", "1000", ip],
            capture_output=True,
            timeout=2,
        )
        return result.returncode == 0
    except Exception as e:
        logger.debug(f"Ping error for {ip}: {e}")
        return False


def generate_ip_range(subnet: str) -> List[str]:
    """
    Generate list of IPs from CIDR subnet notation

    Args:
        subnet: Subnet in CIDR format (e.g., "192.168.1.0/24")

    Returns:
        List of IP addresses in subnet
    """
    try:
        import ipaddress
        network = ipaddress.ip_network(subnet, strict=False)
        # Return all usable IPs (excluding network and broadcast)
        return [str(ip) for ip in network.hosts()]
    except Exception as e:
        logger.error(f"Error generating IP range: {e}")
        return []


def is_lab_subnet(subnet: str) -> bool:
    """
    Verify subnet is in allowed lab range

    Args:
        subnet: Subnet to check

    Returns:
        True if subnet is allowed for scanning
    """
    allowed_subnets = CONFIG["allowed_subnets"]
    return any(subnet.startswith(allowed) for allowed in allowed_subnets)


def get_local_network_info() -> Dict[str, Any]:
    """
    Get information about local network interfaces

    Returns:
        Dictionary with local network details
    """
    import socket
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
        return {
            "hostname": hostname,
            "local_ip": local_ip,
        }
    except Exception as e:
        logger.error(f"Error getting local network info: {e}")
        return {}

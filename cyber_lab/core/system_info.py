"""
System Information Module
Collects CPU, RAM, Disk, and Network statistics
"""

import psutil
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)


def get_system_info() -> Dict[str, Any]:
    """
    Gather comprehensive system information
    Returns dictionary with CPU, memory, disk, and network stats
    """
    try:
        info = {
            "cpu": get_cpu_info(),
            "memory": get_memory_info(),
            "disk": get_disk_info(),
            "network": get_network_info(),
        }
        logger.info("System info collected successfully")
        return info
    except Exception as e:
        logger.error(f"Error collecting system info: {e}")
        return {}


def get_cpu_info() -> Dict[str, Any]:
    """Get CPU usage and core information"""
    try:
        return {
            "percent": psutil.cpu_percent(interval=1),
            "count_logical": psutil.cpu_count(logical=True),
            "count_physical": psutil.cpu_count(logical=False),
            "freq_mhz": psutil.cpu_freq().current if psutil.cpu_freq() else 0,
        }
    except Exception as e:
        logger.error(f"Error getting CPU info: {e}")
        return {}


def get_memory_info() -> Dict[str, Any]:
    """Get RAM usage statistics"""
    try:
        vm = psutil.virtual_memory()
        return {
            "total_gb": vm.total / (1024**3),
            "available_gb": vm.available / (1024**3),
            "percent": vm.percent,
            "used_gb": vm.used / (1024**3),
        }
    except Exception as e:
        logger.error(f"Error getting memory info: {e}")
        return {}


def get_disk_info() -> Dict[str, Any]:
    """Get disk usage statistics"""
    try:
        disk = psutil.disk_usage("/")
        return {
            "total_gb": disk.total / (1024**3),
            "used_gb": disk.used / (1024**3),
            "free_gb": disk.free / (1024**3),
            "percent": disk.percent,
        }
    except Exception as e:
        logger.error(f"Error getting disk info: {e}")
        return {}


def get_network_info() -> Dict[str, Any]:
    """Get network interface statistics"""
    try:
        stats = psutil.net_if_stats()
        interfaces = {}
        for iface, stat in stats.items():
            interfaces[iface] = {
                "is_up": stat.isup,
                "speed_mbps": stat.speed,
                "mtu": stat.mtu,
            }
        return interfaces
    except Exception as e:
        logger.error(f"Error getting network info: {e}")
        return {}

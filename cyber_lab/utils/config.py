"""
Configuration Module
Centralized configuration and security constraints
"""

import os
from typing import Dict, Any

def get_config() -> Dict[str, Any]:
    """
    Get configuration dictionary with security constraints

    Returns:
        Configuration dictionary
    """
    return {
        # Network scanning constraints
        "allow_external_scan": False,  # Only allow localhost/lab subnets
        "allowed_subnets": [
            "127.0.0.1",
            "192.168.",
            "10.",
            "172.16.",
        ],

        # Port scanning constraints
        "max_socket_timeout": 5,  # Maximum timeout in seconds
        "max_ports_per_scan": 1000,  # Maximum ports in one scan
        "default_port_timeout": 3,  # Default timeout

        # API constraints
        "api_host": "127.0.0.1",  # Bind to localhost only
        "api_port": 8000,  # API port
        "api_workers": 4,  # Number of workers

        # Logging
        "log_level": os.getenv("LOG_LEVEL", "INFO"),
        "log_file": "logs/cyber_lab.log",
        "max_log_size_mb": 100,

        # Database
        "db_type": "json",  # json or sqlite
        "db_path": "data/cyber_lab_db.json",

        # Security
        "enable_authentication": False,  # Lab mode - no auth required
        "cors_enabled": True,
        "allowed_origins": ["127.0.0.1:8000", "localhost:8000"],
    }


def get_env(key: str, default: Any = None) -> Any:
    """
    Get environment variable safely

    Args:
        key: Environment variable name
        default: Default value if not set

    Returns:
        Environment variable value or default
    """
    return os.getenv(key, default)


def validate_config(config: Dict[str, Any]) -> bool:
    """
    Validate configuration dictionary

    Args:
        config: Configuration to validate

    Returns:
        True if configuration is valid
    """
    required_keys = [
        "allow_external_scan",
        "allowed_subnets",
        "max_socket_timeout",
        "api_host",
        "api_port",
    ]

    return all(key in config for key in required_keys)

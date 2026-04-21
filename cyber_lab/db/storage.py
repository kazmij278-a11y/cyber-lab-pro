"""
Storage Module
In-memory and JSON-based data persistence
"""

import json
import os
import logging
from typing import Dict, Any, List
from pathlib import Path

logger = logging.getLogger(__name__)


class DataStore:
    """Simple JSON-based data store"""

    def __init__(self, db_path: str = "data/cyber_lab_db.json"):
        """
        Initialize data store

        Args:
            db_path: Path to JSON database file
        """
        self.db_path = db_path
        self.ensure_db_exists()

    def ensure_db_exists(self):
        """Create database file if it doesn't exist"""
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        if not os.path.exists(self.db_path):
            self.write_data({"scans": [], "logs": [], "threats": []})

    def read_data(self) -> Dict[str, Any]:
        """
        Read all data from store

        Returns:
            Dictionary with all stored data
        """
        try:
            with open(self.db_path, "r") as f:
                return json.load(f)
        except Exception as e:
            logger.error(f"Error reading data: {e}")
            return {}

    def write_data(self, data: Dict[str, Any]):
        """
        Write data to store

        Args:
            data: Dictionary to write
        """
        try:
            with open(self.db_path, "w") as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            logger.error(f"Error writing data: {e}")

    def add_scan(self, scan_data: Dict[str, Any]):
        """
        Add scan result to store

        Args:
            scan_data: Scan result dictionary
        """
        data = self.read_data()
        data.setdefault("scans", []).append(scan_data)
        self.write_data(data)

    def add_log_entry(self, log_entry: Dict[str, Any]):
        """
        Add log entry to store

        Args:
            log_entry: Log entry dictionary
        """
        data = self.read_data()
        data.setdefault("logs", []).append(log_entry)
        self.write_data(data)

    def add_threat(self, threat_data: Dict[str, Any]):
        """
        Add threat detection to store

        Args:
            threat_data: Threat dictionary
        """
        data = self.read_data()
        data.setdefault("threats", []).append(threat_data)
        self.write_data(data)

    def get_scans(self) -> List[Dict[str, Any]]:
        """
        Get all stored scans

        Returns:
            List of scan results
        """
        data = self.read_data()
        return data.get("scans", [])

    def get_threats(self) -> List[Dict[str, Any]]:
        """
        Get all detected threats

        Returns:
            List of threats
        """
        data = self.read_data()
        return data.get("threats", [])

    def clear_data(self):
        """Clear all stored data"""
        self.write_data({"scans": [], "logs": [], "threats": []})

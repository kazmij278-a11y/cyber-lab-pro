#!/usr/bin/env python3
"""
System Info Module - Demonstration & Test Script
Shows how to use the system_info module to collect system metrics
"""

import json
import sys
sys.path.insert(0, '/c/Users/admin/cyber pro lab/cyber-lab')

from cyber_lab.core.system_info import (
    get_system_info,
    get_cpu_info,
    get_memory_info,
    get_disk_info,
    get_network_info,
)


def print_section(title: str):
    """Print a formatted section header"""
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}\n")


def display_cpu_info():
    """Display CPU information"""
    print_section("CPU INFORMATION")
    try:
        cpu_data = get_cpu_info()
        if cpu_data:
            print(f"  CPU Usage:           {cpu_data.get('percent', 'N/A')}%")
            print(f"  Logical Cores:       {cpu_data.get('count_logical', 'N/A')}")
            print(f"  Physical Cores:      {cpu_data.get('count_physical', 'N/A')}")
            print(f"  Frequency:           {cpu_data.get('freq_mhz', 'N/A')} MHz")
        else:
            print("  ⚠️  No CPU data available")
    except Exception as e:
        print(f"  ❌ Error: {e}")


def display_memory_info():
    """Display memory (RAM) information"""
    print_section("MEMORY (RAM) INFORMATION")
    try:
        mem_data = get_memory_info()
        if mem_data:
            print(f"  Total RAM:           {mem_data.get('total_gb', 'N/A'):.2f} GB")
            print(f"  Used RAM:            {mem_data.get('used_gb', 'N/A'):.2f} GB")
            print(f"  Available RAM:       {mem_data.get('available_gb', 'N/A'):.2f} GB")
            print(f"  Usage Percentage:    {mem_data.get('percent', 'N/A')}%")
        else:
            print("  ⚠️  No memory data available")
    except Exception as e:
        print(f"  ❌ Error: {e}")


def display_disk_info():
    """Display disk information"""
    print_section("DISK INFORMATION")
    try:
        disk_data = get_disk_info()
        if disk_data:
            print(f"  Total Disk:          {disk_data.get('total_gb', 'N/A'):.2f} GB")
            print(f"  Used Disk:           {disk_data.get('used_gb', 'N/A'):.2f} GB")
            print(f"  Free Disk:           {disk_data.get('free_gb', 'N/A'):.2f} GB")
            print(f"  Usage Percentage:    {disk_data.get('percent', 'N/A')}%")
        else:
            print("  ⚠️  No disk data available")
    except Exception as e:
        print(f"  ❌ Error: {e}")


def display_network_info():
    """Display network interface information"""
    print_section("NETWORK INTERFACES")
    try:
        net_data = get_network_info()
        if net_data:
            for iface, stats in net_data.items():
                status = "UP ✓" if stats.get('is_up') else "DOWN ✗"
                print(f"\n  Interface: {iface}")
                print(f"    Status:    {status}")
                print(f"    Speed:     {stats.get('speed_mbps', 'N/A')} Mbps")
                print(f"    MTU:       {stats.get('mtu', 'N/A')} bytes")
        else:
            print("  ⚠️  No network data available")
    except Exception as e:
        print(f"  ❌ Error: {e}")


def display_all_system_info():
    """Display comprehensive system information as JSON"""
    print_section("COMPLETE SYSTEM INFO (JSON FORMAT)")
    try:
        all_info = get_system_info()
        print(json.dumps(all_info, indent=2))
    except Exception as e:
        print(f"  ❌ Error: {e}")


def main():
    """Main demonstration function"""
    print("\n")
    print("╔" + "="*58 + "╗")
    print("║" + " CYBER LAB - SYSTEM INFORMATION MODULE DEMO ".center(58) + "║")
    print("╚" + "="*58 + "╝")

    # Display individual sections
    display_cpu_info()
    display_memory_info()
    display_disk_info()
    display_network_info()

    # Display complete JSON
    display_all_system_info()

    print("\n" + "="*60)
    print("  Demo completed successfully! ✓")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()

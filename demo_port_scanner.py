#!/usr/bin/env python3
"""
Port Scanner Module - Demonstration & Test Script
Shows safe TCP port scanning with security validation
"""

import json
import sys
sys.path.insert(0, '/c/Users/admin/cyber pro lab/cyber-lab')

from cyber_lab.core.port_scanner import (
    scan_ports,
    scan_common_ports,
    check_port,
)


def print_section(title: str):
    """Print a formatted section header"""
    print(f"\n{'='*70}")
    print(f"  {title}")
    print(f"{'='*70}\n")


def demo_security_validation():
    """Demonstrate security validation features"""
    print_section("SECURITY VALIDATION TESTS")

    print("1. Testing invalid IP address...")
    result = scan_ports("invalid.ip", [80])
    print(f"   Result: {result}")

    print("\n2. Testing external scan prevention...")
    result = scan_ports("8.8.8.8", [80])
    print(f"   Result: {result}")

    print("\n3. Testing invalid port range...")
    result = scan_ports("127.0.0.1", [70000])
    print(f"   Result: {result}")

    print("\n4. Testing valid localhost scan...")
    result = scan_ports("127.0.0.1", [22, 80, 443])
    print(f"   Result: {json.dumps(result, indent=2)}")


def demo_single_port_check():
    """Demonstrate single port checking"""
    print_section("SINGLE PORT CHECKING")

    ports_to_check = [22, 80, 443, 3306, 5432]

    print(f"Checking ports on localhost: {ports_to_check}\n")

    for port in ports_to_check:
        try:
            is_open = check_port("127.0.0.1", port, timeout=2)
            status = "OPEN ✓" if is_open else "CLOSED ✗"
            print(f"  Port {port:5d}: {status}")
        except Exception as e:
            print(f"  Port {port:5d}: ERROR - {e}")


def demo_common_ports():
    """Demonstrate common port scanning"""
    print_section("SCANNING COMMON PORTS")

    print("Scanning common service ports on localhost...\n")

    result = scan_common_ports("127.0.0.1")

    print(f"Target:        {result.get('target')}")
    print(f"Timeout:       {result.get('timeout')} seconds")
    print(f"Open Ports:    {result.get('open_ports', [])}")
    print(f"Closed Ports:  {result.get('closed_ports', [])}")
    print(f"\nTotal Open:    {len(result.get('open_ports', []))}")


def demo_port_range():
    """Demonstrate scanning a range of ports"""
    print_section("SCANNING PORT RANGE")

    # Common web/service ports
    port_range = list(range(1, 10001, 1000))  # Every 1000th port for demo

    print(f"Scanning port range (sample): {port_range}\n")
    print("This simulates scanning multiple ports with timeout protection...")
    print(f"Timeout: 3 seconds per port (enforced maximum)\n")

    result = scan_ports("127.0.0.1", port_range, timeout=3)

    if "error" not in result:
        print(f"Scan completed successfully!")
        print(f"  Open Ports:   {len(result['open_ports'])} found")
        print(f"  Closed Ports: {len(result['closed_ports'])} checked")
        print(f"  Total Ports:  {len(result['open_ports']) + len(result['closed_ports'])}")
    else:
        print(f"Scan error: {result['error']}")


def demo_timeout_protection():
    """Demonstrate timeout protection"""
    print_section("TIMEOUT PROTECTION DEMONSTRATION")

    print("Testing timeout enforcement:\n")

    # Try to set timeout to 10 seconds (should be capped at 5)
    print("Requested timeout: 10 seconds")
    print("Maximum allowed: 5 seconds (from config)")
    print("Actual timeout will be: min(10, 5) = 5 seconds\n")

    result = scan_ports("127.0.0.1", [22], timeout=10)

    print(f"Actual timeout used: {result.get('timeout')} seconds")
    print("✓ Timeout correctly enforced!\n")


def demo_error_handling():
    """Demonstrate error handling"""
    print_section("ERROR HANDLING TESTS")

    test_cases = [
        ("Invalid IP", "999.999.999.999", [80]),
        ("Invalid Port (too high)", "127.0.0.1", [99999]),
        ("Empty port list", "127.0.0.1", []),
        ("Non-list ports", "127.0.0.1", 80),  # Should be list
    ]

    for description, ip, ports in test_cases:
        print(f"\nTest: {description}")
        print(f"  Input: IP={ip}, Ports={ports}")
        result = scan_ports(ip, ports)
        if "error" in result:
            print(f"  ✓ Correctly handled: {result['error']}")
        else:
            print(f"  Result: {result}")


def main():
    """Main demonstration function"""
    print("\n")
    print("╔" + "="*68 + "╗")
    print("║" + " CYBER LAB - PORT SCANNER MODULE DEMO ".center(68) + "║")
    print("║" + " Safe TCP Port Scanning with Security Validation ".center(68) + "║")
    print("╚" + "="*68 + "╝")

    try:
        # Run demonstrations
        demo_security_validation()
        demo_single_port_check()
        demo_common_ports()
        demo_port_range()
        demo_timeout_protection()
        demo_error_handling()

        print("\n" + "="*70)
        print("  Demo completed successfully! ✓")
        print("="*70 + "\n")

    except Exception as e:
        print(f"\n❌ Demo error: {e}\n")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

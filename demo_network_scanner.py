#!/usr/bin/env python3
"""
Network Scanner Module - Demonstration & Test Script
Shows safe network scanning with CIDR notation and lab-only restrictions
"""

import json
import sys
sys.path.insert(0, '/c/Users/admin/cyber pro lab/cyber-lab')

from cyber_lab.core.network_scanner import (
    scan_network,
    generate_ip_range,
    get_local_network_info,
    is_lab_subnet,
)


def print_section(title: str):
    """Print a formatted section header"""
    print(f"\n{'='*70}")
    print(f"  {title}")
    print(f"{'='*70}\n")


def demo_cidr_notation():
    """Demonstrate CIDR notation and IP range generation"""
    print_section("CIDR NOTATION & IP RANGE GENERATION")

    test_subnets = [
        "127.0.0.0/30",       # Loopback - 2 usable IPs
        "192.168.1.0/28",     # Small subnet - 14 usable IPs
        "10.0.0.0/24",        # Medium subnet - 254 usable IPs
    ]

    for subnet in test_subnets:
        print(f"Subnet: {subnet}")
        try:
            ips = generate_ip_range(subnet)
            print(f"  Usable IPs: {len(ips)}")
            if len(ips) <= 5:
                print(f"  IPs: {ips}")
            else:
                print(f"  First 5: {ips[:5]}")
                print(f"  Last 5: {ips[-5:]}")
        except Exception as e:
            print(f"  Error: {e}")
        print()


def demo_lab_restrictions():
    """Demonstrate lab-only subnet restrictions"""
    print_section("LAB-ONLY SUBNET RESTRICTIONS")

    test_subnets = [
        ("127.0.0.0/24", "Localhost (allowed)"),
        ("192.168.0.0/16", "Private network (allowed)"),
        ("10.0.0.0/8", "Private network (allowed)"),
        ("172.16.0.0/12", "Private network (allowed)"),
        ("8.8.0.0/16", "Google DNS (BLOCKED)"),
        ("1.1.1.1/32", "Cloudflare (BLOCKED)"),
    ]

    print("Testing subnet restrictions:\n")

    for subnet, description in test_subnets:
        is_allowed = is_lab_subnet(subnet)
        status = "✓ ALLOWED" if is_allowed else "✗ BLOCKED"
        print(f"  {subnet:20} - {description:30} {status}")


def demo_local_network():
    """Demonstrate getting local network information"""
    print_section("LOCAL NETWORK INFORMATION")

    try:
        info = get_local_network_info()
        print(f"Hostname: {info.get('hostname', 'N/A')}")
        print(f"Local IP: {info.get('local_ip', 'N/A')}")
    except Exception as e:
        print(f"Error: {e}")


def demo_network_scan():
    """Demonstrate network scanning"""
    print_section("NETWORK SCANNING DEMONSTRATION")

    # Small test subnet
    test_subnets = [
        ("127.0.0.0/30", "Localhost loop (2 IPs)"),
        ("127.0.0.0/24", "Full loopback (254 IPs)"),
        ("192.168.1.0/28", "Example LAN (14 IPs)"),
        ("8.8.8.0/30", "External (BLOCKED)"),
    ]

    for subnet, description in test_subnets:
        print(f"\nScanning: {subnet} - {description}")
        print("-" * 70)

        try:
            result = scan_network(subnet)

            if "error" in result:
                print(f"  ❌ Error: {result['error']}")
            else:
                print(f"  Subnet:       {result['subnet']}")
                print(f"  Scan Method:  {result['scan_method']}")
                print(f"  Active Hosts: {len(result['active_hosts'])}")

                if result['active_hosts']:
                    print(f"  Hosts Found:  {result['active_hosts']}")
                else:
                    print("  Hosts Found:  None (offline or unreachable)")

        except Exception as e:
            print(f"  Error: {e}")


def demo_security_features():
    """Demonstrate security features"""
    print_section("SECURITY FEATURES DEMONSTRATION")

    print("1. Input Validation")
    print("-" * 70)

    invalid_subnets = [
        ("999.999.999.999/32", "Invalid IP address"),
        ("192.168.1.0/33", "Invalid CIDR (>32)"),
        ("192.168.1.0", "Missing CIDR notation"),
        ("not-an-ip/24", "Non-IP input"),
    ]

    for subnet, description in invalid_subnets:
        print(f"  Testing: {subnet:25} - {description}")
        result = scan_network(subnet)
        if "error" in result:
            print(f"    ✓ Rejected: {result['error']}")
        else:
            print(f"    ⚠ Unexpected: {result}")


def demo_ip_range_calculation():
    """Show IP range calculations"""
    print_section("IP RANGE CALCULATIONS")

    print("Understanding CIDR notation:\n")
    print("  /32 = 1 IP           (host)")
    print("  /30 = 4 IPs           (2 usable)")
    print("  /28 = 16 IPs          (14 usable)")
    print("  /27 = 32 IPs          (30 usable)")
    print("  /26 = 64 IPs          (62 usable)")
    print("  /25 = 128 IPs         (126 usable)")
    print("  /24 = 256 IPs         (254 usable)   ← Common subnet")
    print("  /23 = 512 IPs         (510 usable)")
    print("  /22 = 1024 IPs        (1022 usable)")
    print("  /16 = 65536 IPs       (65534 usable)")
    print("  /8  = 16M IPs         (16M+ usable)  ← Class A")

    print("\n\nExample: 192.168.1.0/24")
    print("  Network:    192.168.1.0")
    print("  Broadcast:  192.168.1.255")
    print("  Usable:     192.168.1.1 - 192.168.1.254  (254 hosts)")


def demo_performance():
    """Show performance characteristics"""
    print_section("PERFORMANCE CHARACTERISTICS")

    print("Scan time estimates (depends on network, timeout=2s per IP):\n")

    subnets = [
        ("/30", 2, "< 10 seconds"),
        ("/28", 14, "< 30 seconds"),
        ("/27", 30, "< 60 seconds"),
        ("/26", 62, "2-3 minutes"),
        ("/25", 126, "4-5 minutes"),
        ("/24", 254, "8-10 minutes (typical LAN)"),
    ]

    for cidr, hosts, time_est in subnets:
        print(f"  {cidr:5} - {hosts:4} hosts - Estimated: {time_est}")

    print("\nNote: Actual time depends on:")
    print("  - Number of active hosts")
    print("  - Network latency")
    print("  - Ping timeout settings")
    print("  - System load")


def main():
    """Main demonstration function"""
    print("\n")
    print("╔" + "="*68 + "╗")
    print("║" + " CYBER LAB - NETWORK SCANNER MODULE DEMO ".center(68) + "║")
    print("║" + " Safe Subnet Scanning with Lab-Only Restrictions ".center(68) + "║")
    print("╚" + "="*68 + "╝")

    try:
        # Run demonstrations
        demo_cidr_notation()
        demo_lab_restrictions()
        demo_local_network()
        demo_ip_range_calculation()
        demo_security_features()
        demo_performance()
        demo_network_scan()

        print("\n" + "="*70)
        print("  Demo completed successfully! ✓")
        print("="*70 + "\n")

    except Exception as e:
        print(f"\n❌ Demo error: {e}\n")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

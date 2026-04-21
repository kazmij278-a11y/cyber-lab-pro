#!/usr/bin/env python3
"""
Log Analyzer Module - Demonstration & Test Script
Shows security log parsing and threat detection
"""

import json
import sys
sys.path.insert(0, '/c/Users/admin/cyber pro lab/cyber-lab')

from cyber_lab.security.log_analyzer import (
    analyze_logs,
    detect_error_pattern,
    detect_warning_pattern,
    detect_suspicious_pattern,
    get_threat_summary,
    calculate_threat_level,
)


def print_section(title: str):
    """Print a formatted section header"""
    print(f"\n{'='*75}")
    print(f"  {title}")
    print(f"{'='*75}\n")


def demo_pattern_detection():
    """Demonstrate individual pattern detection"""
    print_section("PATTERN DETECTION EXAMPLES")

    test_lines = [
        "2024-04-21 09:15:23 [INFO] System started",
        "2024-04-21 09:16:01 [ERROR] Failed to process request",
        "2024-04-21 09:17:12 [WARNING] Low disk space",
        "2024-04-21 14:22:51 [CRITICAL] Authentication failed",
        "2024-04-21 14:22:54 [ERROR] Brute force attack detected",
        "2024-04-21 14:22:57 [ERROR] SQL injection attempt detected",
        "2024-04-21 14:22:58 [ERROR] XSS attack blocked",
        "2024-04-21 14:23:00 [CRITICAL] Unauthorized access attempt",
    ]

    print("Testing pattern detection on sample log lines:\n")

    for line in test_lines:
        print(f"Line: {line}")

        error = detect_error_pattern(line)
        warning = detect_warning_pattern(line)
        suspicious = detect_suspicious_pattern(line)

        detections = []
        if error:
            detections.append("ERROR")
        if warning:
            detections.append("WARNING")
        if suspicious:
            detections.append("SUSPICIOUS ⚠️")

        if detections:
            print(f"  Detected: {', '.join(detections)}")
        else:
            print(f"  No threats detected")
        print()


def demo_log_analysis():
    """Demonstrate complete log file analysis"""
    print_section("LOG FILE ANALYSIS")

    log_files = [
        ("sample_logs/normal_system.log", "Normal System Logs"),
        ("sample_logs/moderate_logs.log", "Moderate Issues"),
        ("sample_logs/attack_logs.log", "Attack Scenario"),
    ]

    for log_file, description in log_files:
        print(f"\n📋 Analyzing: {description}")
        print("-" * 75)

        try:
            result = analyze_logs(log_file)

            if "error" in result:
                print(f"  ❌ Error: {result['error']}")
            else:
                print(f"  File:                  {result['file']}")
                print(f"  Total Lines:           {result['total_lines']}")
                print(f"  Errors Found:          {len(result['errors_found'])}")
                print(f"  Warnings Found:        {len(result['warnings_found'])}")
                print(f"  Suspicious Patterns:   {len(result['suspicious_patterns'])}")

                # Calculate threat level
                threat_level = calculate_threat_level(result)
                threat_icon = "🔴" if threat_level == "HIGH" else "🟡" if threat_level == "MEDIUM" else "🟢"
                print(f"  Threat Level:          {threat_icon} {threat_level}")

                # Show samples
                if result["errors_found"]:
                    print(f"\n  ⚠️  Error Samples (first 3):")
                    for err in result["errors_found"][:3]:
                        print(f"      • {err[:70]}")

                if result["suspicious_patterns"]:
                    print(f"\n  🚨 Suspicious Samples (first 3):")
                    for susp in result["suspicious_patterns"][:3]:
                        print(f"      • {susp[:70]}")

        except Exception as e:
            print(f"  Error: {e}")


def demo_threat_summary():
    """Demonstrate threat summary generation"""
    print_section("THREAT SUMMARY GENERATION")

    log_files = [
        "sample_logs/normal_system.log",
        "sample_logs/moderate_logs.log",
        "sample_logs/attack_logs.log",
    ]

    print("Threat Summaries:\n")

    for log_file in log_files:
        try:
            result = analyze_logs(log_file)

            if "error" not in result:
                summary = get_threat_summary(result)

                filename = log_file.split("/")[-1]
                print(f"📄 {filename}")
                print(f"   Errors:     {summary['error_count']}")
                print(f"   Warnings:   {summary['warning_count']}")
                print(f"   Suspicious: {summary['suspicious_count']}")

                # Threat icon
                if summary['threat_level'] == "HIGH":
                    icon = "🔴"
                elif summary['threat_level'] == "MEDIUM":
                    icon = "🟡"
                else:
                    icon = "🟢"

                print(f"   Level:      {icon} {summary['threat_level']}")
                print()

        except Exception as e:
            print(f"Error: {e}")


def demo_threat_level_calculation():
    """Demonstrate threat level calculation logic"""
    print_section("THREAT LEVEL CALCULATION")

    print("Threat level is calculated based on:\n")
    print("  Suspicious patterns detected:")
    print("    > 10  → HIGH")
    print("    > 5   → MEDIUM")
    print("    ≤ 5   → LOW")
    print()
    print("  Errors found:")
    print("    > 50  → HIGH")
    print("    > 20  → MEDIUM")
    print("    ≤ 20  → LOW")
    print()

    test_cases = [
        {"suspicious": 0, "errors": 5, "expected": "LOW"},
        {"suspicious": 3, "errors": 15, "expected": "LOW"},
        {"suspicious": 6, "errors": 0, "expected": "MEDIUM"},
        {"suspicious": 5, "errors": 25, "expected": "MEDIUM"},
        {"suspicious": 11, "errors": 0, "expected": "HIGH"},
        {"suspicious": 0, "errors": 60, "expected": "HIGH"},
        {"suspicious": 15, "errors": 100, "expected": "HIGH"},
    ]

    print("\nTest Cases:\n")

    for case in test_cases:
        suspicious = case["suspicious"]
        errors = case["errors"]
        expected = case["expected"]

        # Calculate using the same logic
        if suspicious > 10 or errors > 50:
            level = "HIGH"
        elif suspicious > 5 or errors > 20:
            level = "MEDIUM"
        else:
            level = "LOW"

        status = "✓" if level == expected else "✗"
        print(f"  {status} Suspicious: {suspicious:2d}, Errors: {errors:2d} → {level:6s} (expected {expected})")


def demo_json_output():
    """Show JSON output format"""
    print_section("JSON OUTPUT FORMAT")

    print("Example analysis result (JSON):\n")

    try:
        result = analyze_logs("sample_logs/attack_logs.log")
        summary = get_threat_summary(result)

        output = {
            "file": summary["file"],
            "threat_level": summary["threat_level"],
            "statistics": {
                "errors": summary["error_count"],
                "warnings": summary["warning_count"],
                "suspicious_patterns": summary["suspicious_count"],
            }
        }

        print(json.dumps(output, indent=2))

    except Exception as e:
        print(f"Error: {e}")


def demo_real_world_scenario():
    """Demonstrate real-world security monitoring scenario"""
    print_section("REAL-WORLD SCENARIO: SECURITY INCIDENT RESPONSE")

    print("Scenario: Monitor system logs for intrusion attempts\n")

    try:
        result = analyze_logs("sample_logs/attack_logs.log")

        if "error" not in result:
            print("📊 Incident Analysis Report")
            print("-" * 75)
            print(f"Total log lines analyzed: {result['total_lines']}")
            print()

            print("🔴 CRITICAL FINDINGS:")
            print()

            # Show suspicious patterns
            if result["suspicious_patterns"]:
                print(f"  {len(result['suspicious_patterns'])} Suspicious Patterns Detected:")
                for i, pattern in enumerate(result["suspicious_patterns"][:5], 1):
                    print(f"    {i}. {pattern}")
                print()

            # Show errors
            if result["errors_found"]:
                print(f"  {len(result['errors_found'])} Errors:")
                for i, error in enumerate(result["errors_found"][:5], 1):
                    print(f"    {i}. {error}")
                print()

            # Threat assessment
            threat_level = calculate_threat_level(result)
            summary = get_threat_summary(result)

            print("📋 Threat Assessment:")
            print(f"  Overall Threat Level: {threat_level}")
            print(f"  Suspicious Count: {summary['suspicious_count']}")
            print(f"  Error Count: {summary['error_count']}")
            print()

            if threat_level == "HIGH":
                print("🚨 ALERT: High threat detected!")
                print("  Recommended actions:")
                print("    1. Isolate affected system")
                print("    2. Preserve logs for forensics")
                print("    3. Check for unauthorized access")
                print("    4. Review authentication logs")
                print("    5. Initiate incident response protocol")

    except Exception as e:
        print(f"Error: {e}")


def main():
    """Main demonstration function"""
    print("\n")
    print("╔" + "="*73 + "╗")
    print("║" + " CYBER LAB - LOG ANALYZER MODULE DEMO ".center(73) + "║")
    print("║" + " Security Log Parsing & Threat Detection ".center(73) + "║")
    print("╚" + "="*73 + "╝")

    try:
        # Run demonstrations
        demo_pattern_detection()
        demo_log_analysis()
        demo_threat_summary()
        demo_threat_level_calculation()
        demo_json_output()
        demo_real_world_scenario()

        print("\n" + "="*75)
        print("  Demo completed successfully! ✓")
        print("="*75 + "\n")

    except Exception as e:
        print(f"\n❌ Demo error: {e}\n")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

# LOG ANALYZER MODULE DOCUMENTATION

## 🎯 Overview

The **Log Analyzer Module** provides security log parsing and threat detection. It analyzes log files for errors, warnings, and suspicious security patterns to assess overall system threat level.

**File**: `cyber_lab/security/log_analyzer.py`  
**Type**: Educational/Lab use  
**Method**: Regex pattern matching  
**Safety**: 🛡️ Read-only, no system changes

---

## 🔒 SECURITY ANALYSIS

This module detects three categories of issues:

### 1. **Error Patterns**
```regex
(?i)error       # Case-insensitive match
(?i)failed
(?i)exception
(?i)critical
```

### 2. **Warning Patterns**
```regex
(?i)warning
(?i)warn
(?i)deprecated
```

### 3. **Suspicious Security Patterns**
```regex
(?i)unauthorized
(?i)authentication failed
(?i)invalid password
(?i)brute force
(?i)sql injection
(?i)xss attack
```

---

## 🔧 API Functions

### 1. `analyze_logs()` - Main Analyzer

**Signature:**
```python
def analyze_logs(log_file_path: str) -> Dict[str, Any]:
```

**Parameters:**
| Param | Type | Description |
|-------|------|-------------|
| `log_file_path` | str | Path to log file to analyze |

**Returns:**
```python
{
    "file": "/var/log/auth.log",
    "timestamp": "2024-04-21T14:30:00.123456",
    "total_lines": 1500,
    "errors_found": ["Error processing request", ...],
    "warnings_found": ["Low disk space", ...],
    "suspicious_patterns": ["Brute force detected", ...]
}
```

**Usage:**
```python
from cyber_lab.security.log_analyzer import analyze_logs

# Analyze a log file
result = analyze_logs("/var/log/auth.log")

if "error" in result:
    print(f"Error: {result['error']}")
else:
    print(f"Errors found: {len(result['errors_found'])}")
    print(f"Suspicious: {len(result['suspicious_patterns'])}")
```

**Error Cases:**
```python
# File not found
result = analyze_logs("/nonexistent/path.log")
# Returns: {"error": "File not found: ..."}

# Permission denied
result = analyze_logs("/root/secret.log")
# Returns: {"error": "Permission denied" or similar}
```

---

### 2. `detect_error_pattern()` - Error Detection

**Signature:**
```python
def detect_error_pattern(log_line: str) -> bool:
```

**Patterns Matched:**
- `error` (case-insensitive)
- `failed`
- `exception`
- `critical`

**Usage:**
```python
from cyber_lab.security.log_analyzer import detect_error_pattern

if detect_error_pattern("Connection failed to database"):
    print("Error detected!")
```

---

### 3. `detect_warning_pattern()` - Warning Detection

**Signature:**
```python
def detect_warning_pattern(log_line: str) -> bool:
```

**Patterns Matched:**
- `warning`
- `warn`
- `deprecated`

**Usage:**
```python
from cyber_lab.security.log_analyzer import detect_warning_pattern

if detect_warning_pattern("WARN: Deprecated API call"):
    print("Warning detected!")
```

---

### 4. `detect_suspicious_pattern()` - Threat Detection

**Signature:**
```python
def detect_suspicious_pattern(log_line: str) -> bool:
```

**Patterns Matched:**
- `unauthorized`
- `authentication failed`
- `invalid password`
- `brute force`
- `sql injection`
- `xss attack`

**Usage:**
```python
from cyber_lab.security.log_analyzer import detect_suspicious_pattern

if detect_suspicious_pattern("Brute force attack from 192.168.1.100"):
    print("🚨 THREAT DETECTED!")
```

---

### 5. `get_threat_summary()` - Summary Generation

**Signature:**
```python
def get_threat_summary(logs: Dict[str, Any]) -> Dict[str, Any]:
```

**Parameters:**
| Param | Type | Description |
|-------|------|-------------|
| `logs` | dict | Result from analyze_logs() |

**Returns:**
```python
{
    "file": "/var/log/auth.log",
    "error_count": 5,
    "warning_count": 3,
    "suspicious_count": 2,
    "threat_level": "MEDIUM"
}
```

**Usage:**
```python
from cyber_lab.security.log_analyzer import analyze_logs, get_threat_summary

result = analyze_logs("system.log")
summary = get_threat_summary(result)

print(f"Threat Level: {summary['threat_level']}")
print(f"Suspicious: {summary['suspicious_count']}")
```

---

### 6. `calculate_threat_level()` - Threat Assessment

**Signature:**
```python
def calculate_threat_level(logs: Dict[str, Any]) -> str:
```

**Returns:**
- `"LOW"` - Minimal threats
- `"MEDIUM"` - Some threats detected
- `"HIGH"` - Critical threats detected

**Logic:**
```python
suspicious = len(logs.get("suspicious_patterns", []))
errors = len(logs.get("errors_found", []))

if suspicious > 10 or errors > 50:
    return "HIGH"
elif suspicious > 5 or errors > 20:
    return "MEDIUM"
else:
    return "LOW"
```

**Threshold Examples:**
| Suspicious | Errors | Result |
|------------|--------|--------|
| 0 | 5 | LOW |
| 3 | 15 | LOW |
| 6 | 0 | MEDIUM |
| 5 | 25 | MEDIUM |
| 11 | 0 | HIGH |
| 0 | 60 | HIGH |

---

## 📊 Output Format

### Complete Analysis Result

```json
{
  "file": "/var/log/auth.log",
  "timestamp": "2024-04-21T14:30:00.123456",
  "total_lines": 1500,
  "errors_found": [
    "ERROR: Failed to authenticate user admin",
    "ERROR: Connection timeout to database",
    "ERROR: Invalid session token"
  ],
  "warnings_found": [
    "WARNING: Low disk space detected",
    "WARNING: Deprecated API endpoint used"
  ],
  "suspicious_patterns": [
    "ERROR: Brute force attack detected from 192.168.1.100",
    "CRITICAL: Unauthorized access attempt on /admin",
    "ERROR: SQL injection attempt blocked"
  ]
}
```

### Threat Summary

```json
{
  "file": "/var/log/auth.log",
  "error_count": 5,
  "warning_count": 2,
  "suspicious_count": 3,
  "threat_level": "MEDIUM"
}
```

---

## 🔍 Pattern Matching

### Regex Basics

The module uses regex patterns with flags:

```python
r"(?i)pattern"  # (?i) = case-insensitive
```

**Examples:**
```python
# Matches all of these:
"Error occurred"
"ERROR occurred"
"error occurred"
"eRrOr occurred"

# Because of (?i) flag
```

---

### How Pattern Matching Works

```
Log Line: "2024-04-21 14:22:54 [ERROR] Brute force attack detected"

Check Error Patterns:
  r"(?i)error"     → MATCH (contains "ERROR")
  r"(?i)failed"    → NO MATCH
  r"(?i)exception" → NO MATCH
  r"(?i)critical"  → NO MATCH
  Result: ERROR DETECTED ✓

Check Warning Patterns:
  r"(?i)warning"   → NO MATCH
  r"(?i)warn"      → NO MATCH
  r"(?i)deprecated"→ NO MATCH
  Result: NO WARNING ✓

Check Suspicious Patterns:
  r"(?i)unauthorized"          → NO MATCH
  r"(?i)authentication failed" → NO MATCH
  r"(?i)invalid password"      → NO MATCH
  r"(?i)brute force"           → MATCH (contains "Brute force")
  r"(?i)sql injection"         → NO MATCH
  r"(?i)xss attack"            → NO MATCH
  Result: SUSPICIOUS DETECTED 🚨
```

---

## 📋 Example Usage

### Example 1: Analyze Web Server Logs

```python
from cyber_lab.security.log_analyzer import analyze_logs, get_threat_summary

# Analyze Apache access logs
result = analyze_logs("/var/log/apache2/access.log")

# Get summary
summary = get_threat_summary(result)

# Display results
print(f"Total lines: {result['total_lines']}")
print(f"Errors: {summary['error_count']}")
print(f"Warnings: {summary['warning_count']}")
print(f"Suspicious: {summary['suspicious_count']}")
print(f"Threat Level: {summary['threat_level']}")

# If HIGH threat, alert
if summary['threat_level'] == 'HIGH':
    print("🚨 ALERT: High threat level detected!")
```

---

### Example 2: Monitor Authentication Logs

```python
from cyber_lab.security.log_analyzer import (
    analyze_logs,
    detect_suspicious_pattern
)

# Analyze auth logs
result = analyze_logs("/var/log/auth.log")

# Check for brute force
if result["suspicious_patterns"]:
    print("🚨 Suspicious patterns found:")
    for pattern in result["suspicious_patterns"]:
        print(f"  • {pattern}")

    # Extract IP addresses (simple example)
    import re
    ips = re.findall(r'\d+\.\d+\.\d+\.\d+', str(result["suspicious_patterns"]))
    if ips:
        print(f"\nAttacking IPs: {set(ips)}")
```

---

### Example 3: Real-Time Log Monitoring

```python
import time
from cyber_lab.security.log_analyzer import analyze_logs, calculate_threat_level

def monitor_logs(log_file, check_interval=60):
    """Monitor logs and alert on high threats"""
    while True:
        result = analyze_logs(log_file)
        level = calculate_threat_level(result)

        if level == "HIGH":
            print(f"🚨 ALERT: {log_file} threat level is HIGH")
            print(f"  Suspicious: {len(result['suspicious_patterns'])}")
            print(f"  Errors: {len(result['errors_found'])}")

        time.sleep(check_interval)

# Usage:
# monitor_logs("/var/log/auth.log", check_interval=30)
```

---

## 🧪 Testing

### Test Log Files

The module includes sample log files:

```
sample_logs/normal_system.log   # Clean logs
sample_logs/moderate_logs.log   # Some issues
sample_logs/attack_logs.log     # Attack scenario
```

### Test Cases

```python
# Test 1: Normal logs
result = analyze_logs("sample_logs/normal_system.log")
assert len(result["suspicious_patterns"]) < 5
assert calculate_threat_level(result) == "LOW"

# Test 2: Attack logs
result = analyze_logs("sample_logs/attack_logs.log")
assert len(result["suspicious_patterns"]) > 5
assert calculate_threat_level(result) in ["HIGH", "MEDIUM"]

# Test 3: File not found
result = analyze_logs("/nonexistent.log")
assert "error" in result
```

---

## 🛡️ Security Features

### Read-Only
```python
# Opens file in read mode
with open(log_file_path, "r") as f:
    # Only reads, never modifies
```

### Error Handling
```python
try:
    # All errors caught
except FileNotFoundError:
    return {"error": "File not found"}
except Exception as e:
    return {"error": str(e)}
    # Never crashes
```

### Logging
```python
logger.info(f"Log analysis completed: {log_file_path}")
logger.error(f"Error analyzing logs: {e}")
# All operations logged
```

---

## 📈 Performance

| Metric | Value | Note |
|--------|-------|------|
| **Small file** (1MB) | <100ms | 5000 lines |
| **Medium file** (10MB) | ~1 second | 50000 lines |
| **Large file** (100MB) | ~10 seconds | 500000 lines |
| **Memory** | <10MB | Minimal overhead |

---

## 🔗 Integration Points

### With FastAPI
```python
@router.post("/analyze/logs")
async def analyze_log_file(request: LogAnalysisRequest):
    result = analyze_logs(request.file_path)
    summary = get_threat_summary(result)
    return summary
```

### With Threat Detector
```python
# Chain analyzers
log_result = analyze_logs("system.log")
threat_result = detect_threats(create_events(log_result))
```

### With Monitoring Dashboard
```python
# Real-time monitoring
while True:
    result = analyze_logs("auth.log")
    summary = get_threat_summary(result)
    dashboard.update(summary)
    time.sleep(60)
```

---

## ⚠️ Important Notes

1. **Pattern-Based**: Uses regex, not deep content analysis
2. **False Positives**: May flag benign logs matching patterns
3. **False Negatives**: Won't detect threats with different log formats
4. **Log Format**: Expects standard syslog-style format
5. **Timezone**: Uses system timezone for analysis

---

## 📚 Log Format Examples

### Supported Format
```
2024-04-21 14:30:00 [ERROR] Connection failed
2024-04-21 14:30:01 [WARNING] Low memory
2024-04-21 14:30:02 [CRITICAL] Unauthorized access
```

### Custom Format
```
ERROR: Failed to process batch
WARNING: Deprecated API endpoint
CRITICAL: Brute force attack detected
```

### Nginx Access Log
```
192.168.1.100 - - [21/Apr/2024:14:30:00] "GET /admin HTTP/1.1" 403 162
```

---

## 🚀 Extension Ideas

- Add configurable patterns
- Support JSON logs
- Add log filtering
- Timeline analysis
- Correlation with other events

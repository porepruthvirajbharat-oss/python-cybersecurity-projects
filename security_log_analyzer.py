from collections import Counter
from datetime import datetime

# Sample security logs for learning
security_logs = [
    "2026-12-11 10:00:01 FAILED_LOGIN 192.168.1.10",
    "2026-12-11 10:01:15 SUCCESS_LOGIN 192.168.1.20",
    "2026-12-11 10:02:30 FAILED_LOGIN 192.168.1.10",
    "2026-12-11 10:03:45 FAILED_LOGIN 192.168.1.10",
    "2026-12-11 10:04:50 SUCCESS_LOGIN 192.168.1.30",
    "2026-12-11 10:05:20 FAILED_LOGIN 192.168.1.50",
    "2026-12-11 10:06:10 FAILED_LOGIN 192.168.1.10",
]

def analyze_security_logs(logs):
    failed_attempts = []
    successful_attempts = []

    for log in logs:
        parts = log.split()

        timestamp = " ".join(parts[:2])
        event = parts[2]
        ip_address = parts[3]

        if event == "FAILED_LOGIN":
            failed_attempts.append(ip_address)

        elif event == "SUCCESS_LOGIN":
            successful_attempts.append(ip_address)

    failed_count = Counter(failed_attempts)

    print("CYBERSECURITY LOG ANALYSIS REPORT")
    print("=" * 40)

    print(f"Total Log Entries: {len(logs)}")
    print(f"Successful Logins: {len(successful_attempts)}")
    print(f"Failed Logins: {len(failed_attempts)}")

    print("\nFAILED LOGIN ATTEMPTS BY IP:")
    for ip, count in failed_count.items():
        print(f"{ip}: {count} failed attempts")

    print("\nSECURITY ALERTS:")

    alerts_found = False

    for ip, count in failed_count.items():
        if count >= 3:
            print(
                f"ALERT: Possible brute-force activity "
                f"from {ip} ({count} failed attempts)"
            )
            alerts_found = True

    if not alerts_found:
        print("No suspicious activity detected.")


if __name__ == "__main__":
    analyze_security_logs(security_logs)
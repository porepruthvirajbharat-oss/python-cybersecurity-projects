# Python Cybersecurity Projects
A collection of Python-based cybersecurity projects focused on security automation, networking, and practical security analysis.

## Project 1: Password Strength Checker 
### Overview
A Python application that evaluates password strength using five basic password characteristics.

### Technologies Used
- Python 3
- Regular Expressions (re)
- getpass Module
- GitHub Codespaces

### Features
- Checks password length
- Detects uppercase letters
- Detects lowercase letters
- Checks numeric characters
- Identifies special characters
- Classifies passwords as Weak, Moderate, or Strong
- Hides password input while typing

### How to Run
Run the following command:

python password_strength_checker.py

### Test Results
- Weak Password: Passed
- Moderate Password: Passed
- Strong Password: Passed

### Future Improvements
- Password improvement suggestions
- Common password detection
- Automated unit testing
- Enhanced password security checks

### Author
Prithviraj Pore

### Project Status
Version 1.0 - Initial implementation completed.

## Project 2: Python Network Port Scanner
### Overview
A Python-based network security tool that checks TCP port connectivity on localhost.

### Technologies Used
- Python 3
- Socket Programming
- TCP/IP Networking
- GitHub Codespaces

### Features
- Scans selected TCP ports
- Checks localhost (127.0.0.1)
- Identifies ports accepting connections
- Displays connection results
- Handles socket errors

### How to Run
Run the following command:

python network_port_scanner.py

### Test Results
- Localhost scanning: Passed
- Six TCP ports checked: Passed
- Program execution: Passed
- Python errors: None observed

### Security Note
This project is intended for educational purposes. Only scan systems you own or have permission to test.

### Project Status
Version 1.0 - Initial implementation completed.

## Project 3: Python Security Log Analyzer
### Overview
A Python-based cybersecurity tool that analyzes sample authentication logs to identify repeated failed login attempts and generate security alerts.

### Technologies Used
- Python 3
- Collections Module
- Log Analysis
- Security Monitoring
- GitHub Codespaces

### Features
- Analyzes authentication log entries
- Counts successful and failed login attempts
- Identifies source IP addresses
- Detects repeated failed login attempts
- Generates basic security alerts
- Displays a security analysis report

### How to Run
Run the following command:

python security_log_analyzer.py

### Test Results
- Total log entries analyzed: 7
- Successful logins detected: 2
- Failed logins detected: 5
- Suspicious IP identified: 192.168.1.10
- Security alert generated: Passed
- Python execution: Passed

### Security Note
This project uses synthetic security logs for educational purposes. Repeated failed login attempts may indicate suspicious activity but do not confirm an actual attack.

### Future Improvements
- Real-time log monitoring
- CSV and JSON log analysis
- Automated security reporting
- SIEM integration
- Advanced threat detection

### Project Status
Version 1.0 - Initial implementation completed.

## Project 4: Python File Integrity Monitor

### Overview
A Python-based cybersecurity tool designed to monitor files and detect modifications using cryptographic hashing techniques.

The application creates a baseline of monitored files and compares their current state against the stored baseline to identify changes.

### Technologies Used
- Python 3
- File Hashing
- File Integrity Monitoring
- JSON
- File System Operations
- GitHub Codespaces

### Features
- Creates a baseline of monitored files
- Calculates file hashes
- Detects file modifications
- Compares current files against baseline records
- Generates file integrity reports
- Supports basic security monitoring

### How to Run
Run the following command:

python file_integrity_monitor.py

### Application Menu
- Create Baseline
- Check File Integrity

### Test Results
Baseline creation: Passed
File modification detection: Passed
Integrity verification: Passed
Python execution: Passed

### Security Applications
- File Integrity Monitoring
- Unauthorized Change Detection
- Security Auditing
- System Monitoring
- Incident Investigation

### Security Note
This project is intended for educational purposes.

File modifications indicate changes to monitored content but do not necessarily represent malicious or unauthorized activity.

### Future Improvements
- Real-time file monitoring
- Automated integrity checks
- Email notifications
- File change history
- Security dashboard integration
- SIEM integration

### Project Status
Version 1.0 - Initial implementation completed.
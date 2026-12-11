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
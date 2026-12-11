import re
import getpass

def check_password_strength(password):
    score = 0

    if len(password) >= 12:
        score += 1

    if re.search(r"[A-Z]", password):
        score += 1

    if re.search(r"[a-z]", password):
        score += 1

    if re.search(r"[0-9]", password):
        score += 1

    if re.search(r"[^A-Za-z0-9]", password):
        score += 1

    if score <= 2:
        return "Weak Password"
    elif score <= 4:
        return "Moderate Password"
    else:
        return "Strong Password"


password = getpass.getpass("Enter your password: ")

result = check_password_strength(password)

print("Password Strength:", result)

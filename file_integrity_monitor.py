import hashlib
import json
from pathlib import Path

MONITOR_DIR = Path("monitored_files")
BASELINE_FILE = Path("file_integrity_baseline.json")


def calculate_hash(file_path):
    """Calculate SHA-256 hash of a file."""

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def scan_files():
    """Scan files and calculate their hashes."""

    MONITOR_DIR.mkdir(exist_ok=True)

    file_hashes = {}

    for file_path in MONITOR_DIR.rglob("*"):
        if file_path.is_file():
            relative_path = str(
                file_path.relative_to(MONITOR_DIR)
            )

            file_hashes[relative_path] = calculate_hash(
                file_path
            )

    return file_hashes


def create_baseline():
    """Create the initial file integrity baseline."""

    hashes = scan_files()

    with open(BASELINE_FILE, "w") as file:
        json.dump(hashes, file, indent=4)

    print("Baseline created successfully!")
    print(f"Files monitored: {len(hashes)}")


def check_integrity():
    """Compare current files with the saved baseline."""

    if not BASELINE_FILE.exists():
        print("Baseline not found. Create one first.")
        return

    with open(BASELINE_FILE, "r") as file:
        baseline = json.load(file)

    current = scan_files()

    print("\nFILE INTEGRITY MONITOR REPORT")
    print("=" * 40)

    for filename in current:
        if filename not in baseline:
            print(f"[NEW FILE] {filename}")

        elif current[filename] != baseline[filename]:
            print(f"[MODIFIED FILE] {filename}")

        else:
            print(f"[UNCHANGED] {filename}")

    for filename in baseline:
        if filename not in current:
            print(f"[DELETED FILE] {filename}")


def main():

    print("\nPYTHON FILE INTEGRITY MONITOR")
    print("=" * 40)

    print("1. Create Baseline")
    print("2. Check File Integrity")

    choice = input("\nEnter your choice (1/2): ")

    if choice == "1":
        create_baseline()

    elif choice == "2":
        check_integrity()

    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()
import re
import sys

def main():
    print(validate(input("IPv4 Address: ")))

def validate(ip: str) -> bool:
    # Match 4 groups of digits separated by dots
    if not re.match(r"^\d+\.\d+\.\d+\.\d+$", ip):
        return False

    parts = ip.split(".")
    if len(parts) != 4:
        return False

    for part in parts:
        # Reject leading zeros (except for '0')
        if len(part) > 1 and part.startswith("0"):
            return False
        # Check numeric range
        if not part.isdigit() or not (0 <= int(part) <= 255):
            return False

    return True

if __name__ == "__main__":
    main()

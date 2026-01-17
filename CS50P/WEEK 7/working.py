import re
import sys

def main():
    print(convert(input("Hours: ")))

def convert(s: str) -> str:
    # Match formats like "9:00 AM to 5:00 PM", "9 AM to 5 PM", etc.
    pattern = r"^(\d{1,2})(?::(\d{2}))? (AM|PM) to (\d{1,2})(?::(\d{2}))? (AM|PM)$"
    match = re.match(pattern, s)
    if not match:
        raise ValueError("Invalid format")

    h1, m1, mer1, h2, m2, mer2 = match.groups()

    h1 = int(h1)
    m1 = int(m1) if m1 else 0
    h2 = int(h2)
    m2 = int(m2) if m2 else 0

    # Validate hour and minute ranges
    if not (1 <= h1 <= 12) or not (0 <= m1 < 60) or not (1 <= h2 <= 12) or not (0 <= m2 < 60):
        raise ValueError("Invalid time values")

    def to_24_hour(hour, minute, meridiem):
        if meridiem == "AM":
            hour = 0 if hour == 12 else hour
        else:  # PM
            hour = 12 if hour == 12 else hour + 12
        return f"{hour:02}:{minute:02}"

    start = to_24_hour(h1, m1, mer1)
    end = to_24_hour(h2, m2, mer2)

    return f"{start} to {end}"

if __name__ == "__main__":
    main()

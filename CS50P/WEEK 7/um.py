import re
import sys

def main():
    print(count(input("Text: ")))

def count(s: str) -> int:
    # Match "um" as a whole word, case-insensitive
    return len(re.findall(r'\bum\b', s, re.IGNORECASE))

if __name__ == "__main__":
    main()

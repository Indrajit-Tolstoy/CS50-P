import sys
import csv
import os
from tabulate import tabulate

def main():
    # Check for exactly one command-line argument
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    filename = sys.argv[1]

    # Check if the file ends with .csv
    if not filename.endswith(".csv"):
        sys.exit("Not a CSV file")

    # Check if the file exists
    if not os.path.isfile(filename):
        sys.exit("File does not exist")

    try:
        with open(filename, "r", encoding="utf-8") as f:
            reader = csv.reader(f)
            rows = list(reader)
    except:
        sys.exit("Error reading file")

    # Print ASCII table using tabulate
    print(tabulate(rows[1:], headers=rows[0], tablefmt="grid"))

if __name__ == "__main__":
    main()


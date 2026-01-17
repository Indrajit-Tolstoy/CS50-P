# import sys
# import csv

# def main():
#     # Check for exactly two command-line arguments
#     if len(sys.argv) != 3:
#         sys.exit("Usage: python scourgify.py input.csv output.csv")

#     input_file = sys.argv[1]
#     output_file = sys.argv[2]

#     # Try to read the input file
#     try:
#         with open(input_file, "r", encoding="utf-8") as infile:
#             reader = csv.DictReader(infile)
#             students = []
#             for row in reader:
#                 # Split "name" into first and last
#                 first, last = row["name"].split(" ", 1)
#                 students.append({"first": first, "last": last, "house": row["house"]})
#     except FileNotFoundError:
#         sys.exit("Could not read input file")

#     # Write to the output file
#     with open(output_file, "w", newline="", encoding="utf-8") as outfile:
#         writer = csv.DictWriter(outfile, fieldnames=["first", "last", "house"])
#         writer.writeheader()
#         for student in students:
#             writer.writerow(student)

# if __name__ == "__main__":
#     main()


# import sys
# import csv

# def main():
#     if len(sys.argv) != 3:
#         sys.exit("Usage: python scourgify.py input.csv output.csv")

#     input_file = sys.argv[1]
#     output_file = sys.argv[2]

#     try:
#         with open(input_file, "r", encoding="utf-8") as infile:
#             reader = csv.DictReader(infile)
#             students = []
#             for row in reader:
#                 first, last = row["name"].strip().split(" ", 1)
#                 students.append({"first": first, "last": last, "house": row["house"].strip()})
#     except FileNotFoundError:
#         sys.exit("Could not read input file")

#     with open(output_file, "w", newline="", encoding="utf-8") as outfile:
#         writer = csv.DictWriter(outfile, fieldnames=["first", "last", "house"])
#         writer.writeheader()
#         writer.writerows(students)

# if __name__ == "__main__":
#     main()



# import sys
# import csv

# def main():
#     if len(sys.argv) != 3:
#         sys.exit("Usage: python scourgify.py input.csv output.csv")

#     input_file = sys.argv[1]
#     output_file = sys.argv[2]

#     try:
#         with open(input_file, "r", encoding="utf-8") as infile:
#             reader = csv.DictReader(infile)
#             students = []
#             for row in reader:
#                 name = row["name"].strip()
#                 house = row["house"].strip()
#                 first, last = name.split(" ", 1)
#                 students.append({"first": first, "last": last, "house": house})
#     except FileNotFoundError:
#         sys.exit("Could not read input file")

#     with open(output_file, "w", newline="", encoding="utf-8") as outfile:
#         writer = csv.DictWriter(outfile, fieldnames=["first", "last", "house"])
#         writer.writeheader()
#         for student in students:
#             writer.writerow(student)

# if __name__ == "__main__":
#     main()


import sys
import csv

def main():
    if len(sys.argv) != 3:
        sys.exit("Usage: python scourgify.py input.csv output.csv")

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    students = []

    try:
        with open(input_file, "r", encoding="utf-8") as infile:
            reader = csv.DictReader(infile)
            for row in reader:
                last, first = row["name"].split(", ")
                students.append({
                    "first": first,
                    "last": last,
                    "house": row["house"]
                })
    except FileNotFoundError:
        sys.exit("Could not read input file")

    with open(output_file, "w", newline="", encoding="utf-8") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=["first", "last", "house"])
        writer.writeheader()
        writer.writerows(students)


if __name__ == "__main__":
    main()

import sys

def main():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    filename = sys.argv[1]

    if not filename.endswith(".py"):
        sys.exit("Not a Python file")

    try:
        with open(filename, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except:
        sys.exit("Error reading file")

    code_lines = 0
    in_docstring = False

    for line in lines:
        stripped = line.strip()

        if stripped == "":
            continue
        if stripped.startswith("#"):
            continue

        # Handle docstrings
        if stripped.startswith('"""') or stripped.startswith("'''"):
            # One-line docstring
            if (stripped.endswith('"""') and stripped.count('"""') == 2) or \
               (stripped.endswith("'''") and stripped.count("'''") == 2):
                code_lines += 1
                continue
            # Toggle multiline docstring
            in_docstring = not in_docstring
            code_lines += 1
            continue

        if in_docstring:
            code_lines += 1
            continue

        code_lines += 1

    print(code_lines)

if __name__ == "__main__":
    main()

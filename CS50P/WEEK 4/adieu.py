def main():
    import sys

    names = []

    # Read names until EOF (Ctrl-D)
    for line in sys.stdin:
        names.append(line.strip())

    # Format the farewell message
    if len(names) == 1:
        farewell = names[0]
    elif len(names) == 2:
        farewell = f"{names[0]} and {names[1]}"
    else:
        farewell = ", ".join(names[:-1]) + f", and {names[-1]}"

    print(f"Adieu, adieu, to {farewell}")


if __name__ == "__main__":
    main()

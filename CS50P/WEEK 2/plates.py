def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if not (2 <= len(s) <= 6):
        return False
    if not (s[0].isalpha() and s[1].isalpha()):
        return False

    num_start = False
    for ch in s:
        if not ch.isalnum():
            return False

        if ch.isdigit():
            if not num_start:
                num_start = True
                if ch == "0":
                    return False
        else:
            if num_start:
                return False
    return True


main()

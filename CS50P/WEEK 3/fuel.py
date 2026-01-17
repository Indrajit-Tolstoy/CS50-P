def main():
    while True:
        try:
            frac = input("Fraction:")
            x,y = map(int, frac.split('/'))
            if x > y :
                raise ValueError
            if x < 0 or y < 0 :
                raise ValueError
            if y == 0 :
                raise ZeroDivisionError
            else:
                percent = round((x/y)*100)
                break
        except (ValueError, ZeroDivisionError):
            continue

    if percent <= 1:
        print("E")
    elif percent >= 99:
        print("F")
    else:
        print(f"{percent}%")

main()

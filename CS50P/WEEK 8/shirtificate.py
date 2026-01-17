import sys
import validators
def main():
    email = input("Email: ")
    if validate(email):
        print("Valid")
    else:
        print("Invalid")

def validate(email: str) -> bool:
    return validators.email(email)

if __name__ == "__main__":
    main()

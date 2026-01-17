text = input("enter word:").lower()
if text.startswith("h") and not text.startswith("hello"):
    print("$20")
elif text.startswith("hello"):
    print("$0")
else:
    print("$100")
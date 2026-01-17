import emoji
import re

def convert_emojis(text):
    pattern = r":([a-zA-Z0-9_+-]+):"
    return re.sub(pattern, lambda m: emoji.emojize(f":{m.group(1)}:", language="alias"), text)

text = input("Input: ")
print(f"Output: {convert_emojis(text)}")

text = input("Input: ").strip()
vowel = ["a","e","i","o","u","A","E","I","O","U"]
new = ""
for ch in text:
    if ch not in vowel:
        new += ch
print(new)
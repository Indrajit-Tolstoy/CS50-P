from collections import Counter

bucket = []

while True:
    try:
        item = input("Item: ").strip().lower()
        if item:  # skip empty lines
            bucket.append(item)
    except EOFError:
        print()
        break

counts = Counter(bucket)

# Sort alphabetically
for item in sorted(counts):
    print(f"{counts[item]} {item.upper()}")
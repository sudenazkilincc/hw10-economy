# ai yes
items = []
with open("acnh_items.csv", "r", encoding="utf-8") as f:
    for line in f:
        if line.strip() != "":
            items.append(line.strip().split(","))

header = items.pop(0)
N = header.index("name")
C = header.index("category")
S = header.index("sell")
B = header.index("buy")

print("Total items:", len(items))
print("Columns:", header)


def top(counts, n):
    pairs = []
    for key in counts:
        pairs.append((counts[key], key))
    pairs.sort(reverse=True)
    for i in range(n):
        count, key = pairs[i]
        print(f"{i + 1}. {key:<30} {count:>8,}")


print("\n--- Q1: Top 5 Categories ---")
categories = {}
for item in items:
    cat = item[C]
    if cat in categories:
        categories[cat] += 1
    else:
        categories[cat] = 1

top(categories, 5)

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

print("\n--- Q2: 5 Most Expensive Items (Buy) ---")
buy_pairs = []
for item in items:
    if item[B] != "NA":
        buy_pairs.append((int(item[B]), item[N]))

buy_pairs.sort(reverse=True)
for i in range(5):
    price, name = buy_pairs[i]
    print(f"{i + 1}. {name:<35} {price:>10,}")

print("\n--- Q3: Average Sell Price per Category ---")
cat_sell_total = {}
cat_sell_count = {}

for item in items:
    if item[S] != "NA":
        cat = item[C]
        sell = int(item[S])
        if cat in cat_sell_total:
            cat_sell_total[cat] += sell
            cat_sell_count[cat] += 1
        else:
            cat_sell_total[cat] = sell
            cat_sell_count[cat] = 1

avg_pairs = []
for cat in cat_sell_total:
    avg = cat_sell_total[cat] / cat_sell_count[cat]
    avg_pairs.append((avg, cat))

avg_pairs.sort(reverse=True)
for i in range(len(avg_pairs)):
    avg, cat = avg_pairs[i]
    print(f"{cat:<25} {avg:>10,.1f}")

highest_avg, highest_cat = avg_pairs[0]
avg_pairs.sort()
lowest_avg, lowest_cat = avg_pairs[0]
print(f"\nHighest average: {highest_cat} ({highest_avg:,.1f})")
print(f"Lowest average : {lowest_cat} ({lowest_avg:,.1f})")

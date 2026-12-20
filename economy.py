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

print("\n--- Q4: The Sell vs. Buy Rule ---")
both = 0
match = 0
total_percent = 0
shown = 0

for item in items:
    if item[S] != "NA" and item[B] != "NA":
        sell = int(item[S])
        buy = int(item[B])
        if buy > 0:
            both += 1
            total_percent += sell / buy * 100
            if sell == buy // 4:
                match += 1
            elif shown < 5:
                print(f"Different: {item[N]} (sell {sell:,}, buy {buy:,})")
                shown += 1

avg_percent = total_percent / both
print(f"Items with both sell and buy: {both:,}")
print(f"Follows sell == buy // 4    : {match:,} ({match / both * 100:.1f}%)")
print(f"Average sell / buy ratio    : {avg_percent:.1f}%")
print("Design note: Lower sell price (~25%) stops buy-sell money tricks.")

print("\n--- Q5: Unbuyable Items by Category ---")
not_buyable = 0
na_by_cat = {}

for item in items:
    if item[B] == "NA":
        not_buyable += 1
        cat = item[C]
        if cat in na_by_cat:
            na_by_cat[cat] += 1
        else:
            na_by_cat[cat] = 1

print(
    f"Unbuyable items (buy == NA): {not_buyable:,} ({not_buyable / len(items) * 100:.1f}%)"
)
print("Top 3 categories with unbuyable items:")
top(na_by_cat, 3)

top_cat = ""
for cat in categories:
    if top_cat == "" or categories[cat] > categories[top_cat]:
        top_cat = cat

most_exp_price, most_exp_name = buy_pairs[0]
n = len(items)

print("\n" + "=" * 50)
print(f"{'ACNH ECONOMY REPORT':^50}")
print("=" * 50)
print(f"{'Total items':<22}{n:>28,}")
print(f"{'Categories':<22}{len(categories):>28,}")
print(f"{'Biggest category':<22}{top_cat:>28}")
print("-" * 50)
print(f"{'Most expensive buy':<22}{most_exp_price:>28,}")
print(f"{'Top item name':<22}{most_exp_name:>28}")
print(f"{'Highest avg sell':<22}{highest_cat:>28}")
print(f"{'Lowest avg sell':<22}{lowest_cat:>28}")
print("-" * 50)
print(f"{'Sell and buy items':<22}{both:>28,}")
print(f"{'Avg sell / buy':<22}{avg_percent:>27.1f}%")
print(f"{'Follows buy // 4':<22}{match / both * 100:>27.1f}%")
print(f"{'Unbuyable (NA)':<22}{not_buyable / n * 100:>27.1f}%")
print("=" * 50)

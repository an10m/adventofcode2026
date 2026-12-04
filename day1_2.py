input = """

"""

numbers = [int(n) for n in input.split()]

counts = {}
for n in numbers:
    counts[n] = counts.get(n, 0) + 1

top3 = sorted(counts, key=counts.get, reverse=False)[:3]

product = 1
for n in top3:
    product *= n

print("top3:", top3)
print("ko'paytma:", product)
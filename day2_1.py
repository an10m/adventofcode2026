input = ""

points = ["r"] + list(input)

# hohlagan nuqtadan bo'lishi mumkin bo'lgan keyingi hohlagan nuqtaga shu orqali borish mumkin
way = "roygbvroygbv"

steps = []
for n in range(len(points) - 1):
    current = points[n]
    next = points[n + 1]
    steps.append((way[(way.find(current) + 1):].find(next) + 1))

total = 0
for n in steps:
    total += n

print("steps:", steps)
print("jami:", total)
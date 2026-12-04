input = ""

points = ["r"] + list(input)

def distance(first, next):
    # hohlagan nuqtadan bo'lishi mumkin bo'lgan keyingi hohlagan nuqtaga shu orqali borish mumkin
    way = "roygbvroygbv"
    return (way[(way.find(first) + 1):].find(next) + 1)

steps = []
while len(points) > 1:
    current = points[0]
    possible_move = []
    for i in range(1, len(points)):
        possible_move.append(distance(current, points[i]))
    steps.append(max(possible_move))
    del points[0]
    points = [points.pop(possible_move.index(max(possible_move)))] + points

total = 0
for n in steps:
    total += n

print("steps:", steps)
print("jami:", total)
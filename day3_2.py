input = """
"""

points = list(input.replace("\n", ""))
num_side = int(len(points) ** 0.5)

tags_set = set()
for c in range(len(points)):
    if points[c] == "#":
        tags_set.add((int(c // num_side), int(c % num_side)))

#fit = set()
total = 0
for n in range(1, num_side):
    for i in range(len(points)):
        current = (int(i // num_side), int(i % num_side))
        for move in range(0, n):
            if {(current[0] + move, current[1]), (current[0] + n, current[1] + move), (current[0], current[1] + n - move), (current[0] + n - move, current[1] + n)} <= tags_set:
                total += 1
    print("Hozirgina ", num_side, " tomondan ", n, "inchisi tugadi")

print("jami:", total)
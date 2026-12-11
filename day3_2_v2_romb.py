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
        for move in range(0, num_side - 1):
            #if (current[0] > 0 and current[1] > 0 and current[0] + n - move > 0 and current[1] + n - move > 0):
                #print({(current[0] + move, current[1]), (current[0] + n, current[1] + move), (current[0] - move, current[1] + n), (current[0] + n, current[1] + n - move)})
            if {(current[0] + move, current[1]), (current[0] + n, current[1] + move), (current[0], current[1] + n - move), (current[0] + n - move, current[1] + n)} <= tags_set:
                total += 1
                #fit.add(((current[0] + move + 1, current[1] + 1), (current[0] + n + 1, current[1] + move + 1), (current[0] + 1, current[1] + n - move + 1), (current[0] + n - move + 1, current[1] + n + 1)))

print("jami:", total)
#print(fit)
#print(tags_set)
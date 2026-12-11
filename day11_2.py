input = """
"""

commands = list(input.split("\n"))

matches = []

for starter in range(-1000, 1000):         # change the range to trillions, I guess
    acc = starter

    for command in commands:
        elements = list(command.split())
        if "if" in elements:
            if eval(" ".join(elements[6:9])):
                exec(" ".join(elements[0:5]))
        else:
            exec(command)

    if acc == 2026:
        matches.append(starter)
        
print(matches, "\n", len(matches))


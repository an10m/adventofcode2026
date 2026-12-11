input = """
"""

commands = list(input.split("\n"))

acc = 2026

for command in commands:
    elements = list(command.split())
    if "if" in elements:
        if eval(" ".join(elements[6:9])):
            exec(" ".join(elements[0:5]))
    else:
        exec(command)
        
print(acc)


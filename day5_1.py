input = """
"""

from itertools import product

buttons = list(input.replace("[", "").replace("]", "").split())

def apply_button(current, button):
    if button == "bksp":
        return current // 10
    elif button == "oct":
        return int(format(current, 'o'))
    elif button.startswith("*"):
        return current * int(button[1:])
    elif button.startswith("/"):
        return current // int(button[1:])
    elif button.find("->") != -1:
        return int(str(current).replace(button[0], button[3]))
    else:
        return current * 10 + int(button)

possible_values = set()
possible_button_combinations = [
    list(product(buttons, repeat=1)),
    list(product(buttons, repeat=2)),
    list(product(buttons, repeat=3))
]
# print("possible_button_combinations:", *possible_button_combinations)

for combinations in possible_button_combinations:
    for this_combination in combinations:
        current = 0
        for button in this_combination:
            current = apply_button(current, button)
        possible_values.add(current)
        # print(this_combination, combinations, possible_values)
# print("possible_values:", possible_values)

total = sum(possible_values)
print("jami:", total)
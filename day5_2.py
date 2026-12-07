input = """[9] [*9] [/2] [1->9] [oct] [bksp]
"""

from itertools import product

buttons = list(input.replace("[", "").replace("]", "").split())

def apply_button(current, button):
    if button == "bksp":
        return current // 10
    elif button == "oct":
        if len(format(current, 'o')) > 4:
            return current
        return int(format(current, 'o'))
    elif button.startswith("*"):
        if len(str(current * int(button[1]))) > 4:
            return current        
        return current * int(button[1])
    elif button.startswith("/"):
        return current // int(button[1])
    elif button.find("->") != -1:
        return int(str(current).replace(button[0], button[3]))
    else:
        if len(str(current)) == 4:
            return current        
        return current * 10 + int(button)

possible_values = set()
possible_button_combinations = [
    list(product(buttons, repeat=r)) for r in range(1, 10) # for now, I don't have any other idea than increasing the range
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
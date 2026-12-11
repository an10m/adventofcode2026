input = """
"""

commands = input.split("\n")

target_ranges = [(2026, 2026)]

def merge_ranges(ranges):
    merged_ranges = []
    for (low, high) in sorted(ranges):
        if merged_ranges and low <= merged_ranges[-1][1] + 1:
            previous_low, previous_high = merged_ranges[-1]
            merged_ranges[-1] = (previous_low, max(previous_high, high))
        else:
            merged_ranges.append((low, high))
    return merged_ranges

for command in commands[::-1]:
    # print(len(commands), "dan", commands[::-1].index(command), "inchi") 
    elements = command.split()

    condition_operator = None
    condition_number = None
    if "if" in elements:
        condition_operator = elements[7]
        condition_number = int(elements[8])

    possible_value_ranges = []
    for (low, high) in target_ranges:   
        if elements[3] == "+":
            before_low = low - int(elements[4])
            before_high = high - int(elements[4])
        else:
            before_low = int(elements[2]) - high
            before_high = int(elements[2]) - low

        if condition_operator == ">":
            before_low = max(before_low, condition_number + 1)
            if low <= condition_number:
                possible_value_ranges.append((low, min(high, condition_number)))
        if condition_operator == "<":
            before_high = min(before_high, condition_number - 1)
            if high >= condition_number:
                possible_value_ranges.append((max(low, condition_number), high))

        if before_low <= before_high:
            possible_value_ranges.append((before_low, before_high))

    target_ranges = merge_ranges(possible_value_ranges)

# print(target_ranges)
print("Boshlanish nuqtalari soni: ", sum(high - low + 1 for (low, high) in target_ranges))

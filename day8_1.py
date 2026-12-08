seed = """
"""
start = 0
length = 0

import math

"""
start + length + 1 <= num_cycle(num_cycle + 1)/2 + len(seed)
num_cycle^2 + num_cycle + 2 * (len(seed) - start - length - 1) >= 0
D = 1 - 8 * (len(seed) - start - length - 1)
num_cycle = (-1 + D**0.5) / 2
"""

current = seed
for i in range(math.ceil((-1 + (1 - 8 * (len(seed) - start - length - 1))**0.5) / 2)):
    this_cycle = ""
    for j in range(i + 1):
        this_cycle += current[2 * i - j]
        # print("this_cycle:", this_cycle)
    current += this_cycle
    # print("current:", current)
# print("current:", current, len(current))

print(current[start - 1:start + length - 1])
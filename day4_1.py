input = """
"""

from itertools import product
import re

barcodes = list(input.split())

total = 0

for barcode in range(len(barcodes)):
    print(len(barcodes), "dan", barcode, "inchi boshlandi")
    lowest_num = len(barcodes[barcode])
    this_barcode_elements = set(barcodes[barcode])
    if "?" in this_barcode_elements:
        this_barcode_elements.remove("?")
        if len(this_barcode_elements) == 0:
            this_barcode_elements.add("r")
    possible_combinations = []
    for length_combination in range(1, len(barcodes[barcode]) + 1):
        possible_combinations += product(this_barcode_elements, repeat=length_combination)
    # print(barcodes[barcode], possible_combinations)
    # print(barcode, barcodes[barcode], this_barcode_elements)
    combinations = []
    for combination in possible_combinations:
        combinations.append("".join(combination))
    # print(combinations)
    regex_barcode = barcodes[barcode].replace("?", ".")
    for current in combinations:
        made_sequence = current * len(regex_barcode)
        # print(regex_barcode, current, made_sequence[:len(regex_barcode)], re.match(regex_barcode, made_sequence[:len(regex_barcode)]), len(current), lowest_num)
        if re.match(regex_barcode, made_sequence[:len(regex_barcode)]) and len(current) < lowest_num:
            # print(current, regex_barcode)
            lowest_num = len(current)
    # print(lowest_num)
    total += lowest_num

print(total)


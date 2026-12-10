input = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""

from itertools import product
import re

barcodes = input.replace("\n", "")

barcode_elements = {"r", "o", "y", "g", "b", "v"}

possible_combinations = []
for length_combination in range(1, len(barcodes) + 1):
    possible_combinations += product(barcode_elements, repeat=length_combination)

combinations = []
for combination in possible_combinations:
    combinations.append("".join(combination))

regex_barcode = barcodes.replace("?", ".")
lowest_num = len(regex_barcode)
for current in combinations:
    made_sequence = current * len(regex_barcode)    
    if re.match(regex_barcode, made_sequence[:len(regex_barcode)]) and len(current) < lowest_num:
                lowest_num = len(current)

print("eng qisqa kombinatsiya uzunligi", lowest_num)


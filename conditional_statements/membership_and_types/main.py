# Product details
description = "Imported honey, raw and unfiltered"
price = "5.99"
count = 120

# Write your code here
# check if 'raw' exsists in the description, store results in contains_raw
contains_raw = "raw" in description
# check if 'imported' exists in description. store result in contains_imported
contains_Imported = "Imported" in description
# check if price is a type of float, store results in price_is_float
price_is_float = type(price) ==float
#check if count is a type of type int, store in count_is_int
count_is_int = type(count) == int
print("Contains 'raw':", contains_raw)
print("Contains 'Imported':", contains_Imported)
print("Is price a float?:", price_is_float)
print("Is count an integer?:", count_is_int)
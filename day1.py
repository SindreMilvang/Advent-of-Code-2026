from collections import Counter

with open("inputs/day1.txt") as file:
    puzzle_input = file.read().split("\n")
puzzle_input = list(map(int, puzzle_input))

most_common_values = Counter(puzzle_input).most_common(3)
most_least_values = Counter(puzzle_input).most_common()[-3:]

product_most_common = 1
for value, count in most_common_values:
    product_most_common *= value

product_least_common = 1
for value, count in most_least_values:
    product_least_common *= value


print(f"Product of 3 most common values: {product_most_common}")
print(f"Product of 3 least common values: {product_least_common}")
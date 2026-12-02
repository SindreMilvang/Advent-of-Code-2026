from collections import Counter

with open("inputs/day2.txt") as f:
    input_string = f.read()

letter_to_index = { 
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
    "r": 6
    }

def find_distance(input_string):
    total_distance = 0
    last_letter = "r"
    for letter in input_string:
        distance = letter_to_index[letter] - letter_to_index[last_letter]
        if distance <= 0:
            distance += 6
        total_distance += distance
        last_letter = letter
    return total_distance

def maximise_distance(input_string):
    letter_count = Counter(input_string).most_common()
    maximised_string = ""
    max_distance_letter_order = "rvbgyo"
    for letter in max_distance_letter_order:
        if letter in input_string:
            count = dict(letter_count)[letter]
            maximised_string += count*letter
    return maximised_string

total_distance = find_distance(input_string)

optimised_string = maximise_distance(input_string)
optimised_distance = find_distance(optimised_string)

print(total_distance)
print(optimised_distance)

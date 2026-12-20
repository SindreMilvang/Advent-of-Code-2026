from functools import partial

with open("inputs/day5.txt") as f:
    input_data = f.read().split(" ")


# defining the operations
def backspace(number):
    if number > 9:
        new_number = str(number)[:-1]
    else:
        new_number = 0
    return int(new_number)

def octal_representation(number):
    return int("%o" % number)

def append_number(number, button_value):
    if number == 0:
        new_number = button_value
    else:
        new_number = int(str(number) + str(button_value))
    return new_number

def multiply(number, button_value):
    return number*button_value

def substitute(number, sub_out, sub_in):
    number_as_list = list(str(number))
    for index, digit in enumerate(number_as_list):
        if digit == str(sub_out):
            number_as_list[index] = str(sub_in)
    new_number = ""
    for digit in number_as_list:
        new_number += digit
    return int(new_number)

def divide(number, button_value):
    return number//button_value


button_to_func = {
    "[oct]": octal_representation,
    "[bksp]": backspace,
    "[6]": partial(append_number, button_value=6),
    "[*9]": partial(multiply, button_value=9),
    "[1->9]": partial(substitute, sub_out=1, sub_in=9),
    "[/3]": partial(divide, button_value=3),
    "[*7]": partial(multiply, button_value=7),
    "[0->9]": partial(substitute, sub_out=0, sub_in=9),
    "[3]": partial(append_number, button_value=3)
}

possible_numbers = set()
for button1 in input_data:
    for button2 in input_data:
        for button3 in input_data:
            func1, func2, func3 = button_to_func[button1], button_to_func[button2], button_to_func[button3]
            possible_number = func1(func2(func3(0)))
            possible_numbers.add(possible_number)
possible_numbers = set(map(int, possible_numbers))
print("Possible numbers with 3 button presses", sum(possible_numbers))

# Part 2




## Tree search?
possible_numbers = set({0})
stack = list((number, button) for number, button in zip(9*[0], button_to_func.keys()))
number = 0
while stack:
    number, button = stack.pop()
    func = button_to_func[button]
    number = func(number)
    if len(str(number)) > 4:
        continue
    elif number in possible_numbers:
        continue
    else:
        possible_numbers.add(number)
        stack.extend(list((number, button) for number, button in zip(9*[number], button_to_func.keys())))

#print(set(list(range(10000))) - possible_numbers)
print(sum(possible_numbers))
print("sum of all 4-digit numbers", sum(list(range(10000))))

    












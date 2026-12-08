with open("inputs/day4.txt") as f:
    barcodes = f.readlines()

def least_amount_of_instructions(barcode: str):
    for num_of_instructions in range(1, len(barcode) + 1):
        potential_barcode = list(barcode)
        valid_instruction_pattern = True

        for i in range(num_of_instructions):
            every_nth_letter = potential_barcode[i::num_of_instructions]
            num_of_visible_letters = len(set(every_nth_letter) | set("?")) - 1
            if num_of_visible_letters > 1:
                valid_instruction_pattern = False
                break
            elif num_of_visible_letters == 1:
                letter = list(set(every_nth_letter) - set("?"))[0]
                for j in range(i, len(barcode), num_of_instructions):
                    potential_barcode[j] = letter
            else:
                pass

        if valid_instruction_pattern == True:
            return num_of_instructions
    return num_of_instructions

total_instructions = 0
for barcode in barcodes:
    total_instructions += least_amount_of_instructions(barcode.strip())

print(f"{total_instructions=}")

# part 2
long_barcode = ""
for barcode in barcodes:
    long_barcode += barcode.strip()
total_instructions_long = least_amount_of_instructions(long_barcode)

print(f"total instructions for long barcode: {total_instructions_long}")
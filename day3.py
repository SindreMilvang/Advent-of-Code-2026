with open("inputs/day3.txt") as f:
    input_strings = f.readlines()
    input_list = [list(string.strip()) for string in input_strings]


# Part 1
def count_squares(forest):
    """
    Returns the number of squares in the forest
    
    forest: 2d list with elements either "." or "#" 
    """
    shortest_forest_side_length = min(len(forest), len(forest[0]))

    square_count = 0
    for square_size in range(2, shortest_forest_side_length + 1):
        for i in range(len(forest) - square_size + 1):
            for j in range(len(forest[0]) - square_size + 1):
                if forest[i][j] == "#":
                    if forest[i + square_size - 1][j] == "#":
                        if forest[i][j + square_size - 1] == "#":
                            if forest[i + square_size - 1][j + square_size - 1] == "#":
                                square_count += 1
    return square_count


# Part 2
def check_two_last_corners(forest, two_first_corners):
    """
    Returns True if it finds a tree at the two remaining corners of a potential square.

    forest: 2d list with elements either "." or "#" 
    two_first_corners: tuple of positions of two trees
    """
    left_corner, right_corner = two_first_corners
    horisontal_distance = right_corner[1] - left_corner[1] # 1
    vertical_distance = right_corner[0] - left_corner[0] # 0
    third_corner = False
    fourth_corner = False
    try:
        if right_corner[1] - vertical_distance < 0:
            pass    
        elif forest[right_corner[0] + horisontal_distance][right_corner[1] - vertical_distance] == "#":
            third_corner = True
    except:
        pass
    try:
        if left_corner[1] - vertical_distance < 0:
            pass
        elif forest[left_corner[0] + horisontal_distance][left_corner[1] - vertical_distance] == "#":
            fourth_corner = True
    except:
            pass
    return third_corner and fourth_corner

def count_squares_any_rotation(forest):
    square_count = 0
    for i in range(len(forest)):
        for j in range(len(forest[0])):
            if forest[i][j] == "#":
                # Checkin only elements to the right and below (or on line) to avoid overcounting
                for k in range(i, len(forest)):
                    for l in range(j + 1, len(forest[0])):
                        if forest[k][l] == "#":
                            if check_two_last_corners(forest, ((i, j), (k, l))):
                                square_count += 1
    return square_count



print(count_squares(input_list))
print(count_squares_any_rotation(input_list))
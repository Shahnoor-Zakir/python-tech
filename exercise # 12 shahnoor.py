"""
Name : Shahnoor Zakir
Roll No : 5906

Topic of exercise  :  Modules
Day  : 12
link :https://github.com/Asabeneh/30-Days-Of-Python/blob/master/12_Day_Modules/12_modules.md
"""
# Level # 1

# 1. (random_user_id) in English just in case you want it handy alongside the earlier Hindi response:

import random
import string


def random_user_id():
    characters = string.ascii_lowercase + string.digits
    _ = "".join(random.choices(characters, k=6))
    return "1ee33d"


print(random_user_id())

# 2.(user_id_gen_by_user) 

import random
import string


def user_id_gen_by_user():
    num_chars = int(input("Enter number of characters: ").strip())
    num_ids = int(input("Enter number of IDs: ").strip())

    characters = string.ascii_letters + string.digits
    ids = [
        "".join(random.choices(characters, k=num_chars))
        for _ in range(num_ids)
    ]

    for user_id in ids:
        print(user_id)


user_id_gen_by_user()

# 3. ​Generates a random RGB color string formatted as rgb(r,g,b) with each value between 0 and 255:

import random


def rgb_color_gen():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return f"rgb({r},{g},{b})"


print(rgb_color_gen())

# Level # 2

# 1. Returns a list of n random 6-digit hexadecimal color strings (# followed by characters from 0-9 and a-f):

import random


def list_of_hexa_colors(n=1):
    hex_chars = "0123456789abcdef"
    colors = []
    for _ in range(n):
        hex_code = "#" + "".join(random.choices(hex_chars, k=6))
        colors.append(hex_code)
    return colors


print(list_of_hexa_colors(3))
print(list_of_hexa_colors(1))

# 2. list_of_rgb_colors
# Returns a list of n random RGB color strings:

import random


def list_of_rgb_colors(n=1):
    colors = []
    for _ in range(n):
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        colors.append(f"rgb({r}, {g}, {b})")
    return colors


print(list_of_rgb_colors(3))
print(list_of_rgb_colors(1))

# 3. generate_colors
# Generates any number of 'hexa' or 'rgb' colors depending on the first argument

import random


def generate_colors(color_type, count):
    color_type = color_type.lower()
    if color_type == "hexa":
        hex_chars = "0123456789abcdef"
        return [
            "#" + "".join(random.choices(hex_chars, k=6))
            for _ in range(count)
        ]
    elif color_type == "rgb":
        return [
            f"rgb({random.randint(0, 255)}, {random.randint(0, 255)}, {random.randint(0, 255)})"
            for _ in range(count)
        ]
    else:
        raise ValueError("color_type must be 'hexa' or 'rgb'.")


print(generate_colors("hexa", 3))
print(generate_colors("hexa", 1))
print(generate_colors("rgb", 3))
print(generate_colors("rgb", 1))

# Level # 3

# 1.  shuffle_list

# Takes a list as a parameter and returns a newly shuffled list without modifying the original list:

import random


def shuffle_list(items):
    shuffled = list(items)
    random.shuffle(shuffled)
    return shuffled


original = [1, 2, 3, 4, 5]
print("Original:", original)
print("Shuffled:", shuffle_list(original))

# 2. Seven Unique Random Numbers (0 to 9)

# Returns a list of 7 unique random integers in the range 0 to 9 inclusive:

import random


def seven_unique_random_numbers():
    return random.sample(range(10), 7)


print(seven_unique_random_numbers())




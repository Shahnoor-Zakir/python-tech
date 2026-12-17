"""
Name : Shahnoor Zakir
Roll No : 5906

Topic of exercise  : Functions
Day  : 11
link :https://github.com/Asabeneh/30-Days-Of-Python/blob/master/11_Day_Functions/11_functions.md
"""
# Level # 1

# 1. Add two numbers

def add_two_numbers(a, b):
    return a + b

print(add_two_numbers(5, 3))

# 2. Area of circle

import math

def area_of_circle(r):
    return math.pi * r * r

print(area_of_circle(5))

# 3. Add all numbers

def add_all_nums(*args):
    total = 0
    for item in args:
        # Exclude booleans since bool is a subclass of int in Python
        if isinstance(item, bool) or not isinstance(item, (int, float)):
            return f"Invalid input '{item}': all arguments must be numbers (int or float)."
        total += item
    return total

print(add_all_nums(1, 2, 3.5, 4))
print(add_all_nums(1, "two", 3))

# 4. Calculate celsius to fahrenheit

def convert_celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32

print(convert_celsius_to_fahrenheit(0))
print(convert_celsius_to_fahrenheit(37))

# 5. Check  season

def check_season(month):
    m = month.strip().capitalize()
    if m in ("December", "January", "February"):
        return "Winter"
    elif m in ("March", "April", "May"):
        return "Spring"
    elif m in ("June", "July", "August"):
        return "Summer"
    elif m in ("September", "October", "November"):
        return "Autumn"
    else:
        return "Invalid month"

print(check_season("March"))
print(check_season("November"))

# 6. Calculate slope

# For a linear equation in slope-intercept form (y = mx + b), or two points (x_1, y_1) and (x_2, y_2), slope m is \frac{y_2 - y_1}{x_2 - x_1}:

def calculate_slope(x1, y1, x2, y2):
    if x2 == x1:
        raise ValueError("Slope is undefined for a vertical line (x1 == x2).")
    return (y2 - y1) / (x2 - x1)

print(calculate_slope(2, 4, 6, 12))

# 7. Solve_quadratic_eqn

# For ax^2 + bx + c = 0 (a \neq 0), using the quadratic formula x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}:

import cmath
import math

def solve_quadratic_eqn(a, b, c):
    if a == 0:
        raise ValueError("Coefficient 'a' cannot be zero in a quadratic equation.")
    discriminant = b**2 - 4 * a * c
    if discriminant >= 0:
        sqrt_d = math.sqrt(discriminant)
        x1 = (-b + sqrt_d) / (2 * a)
        x2 = (-b - sqrt_d) / (2 * a)
        return (x1, x2) if x1 != x2 else (x1,)
    else:
        sqrt_d = cmath.sqrt(discriminant)
        x1 = (-b + sqrt_d) / (2 * a)
        x2 = (-b - sqrt_d) / (2 * a)
        return (x1, x2)

print(solve_quadratic_eqn(1, -5, 6))
print(solve_quadratic_eqn(1, 2, 5))

# 8. Print list

def print_list(items):
    for item in items:
        print(item)

print_list(["Python", "JavaScript", "Rust"])

# 9. Reverse_list
# Using a for loop to build a reversed copy without mutating the original list

def reverse_list(arr):
    reversed_arr = []
    for i in range(len(arr) - 1, -1, -1):
        reversed_arr.append(arr[i])
    return reversed_arr

print(reverse_list([1, 2, 3, 4, 5]))
print(reverse_list(["A", "B", "C"]))

# 10. capitalize_list_items
# ​Capitalizing each string item in the list and returning a new list

def capitalize_list_items(items):
    return [item.capitalize() for item in items]

print(capitalize_list_items(["potato", "tomato", "mango", "milk"]))
print(capitalize_list_items(["hello world", "python"]))


# 11. 11. add_item
# Returning a new list with the item appended at the end (avoiding unexpected side effects on the original list):

def add_item(items, item):
    new_list = list(items)
    new_list.append(item)
    return new_list

food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']
print(add_item(food_stuff, 'Meat'))

numbers = [2, 3, 7, 9]
print(add_item(numbers, 5))

# 12. remove_item
# Returning a new list with the specified item removed (without mutating the original list):

def remove_item(items, item):
    new_list = list(items)
    if item in new_list:
        new_list.remove(item)
    return new_list

food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']
print(remove_item(food_stuff, 'Mango'))

numbers = [2, 3, 7, 9]
print(remove_item(numbers, 3))

# 13. sum_of_numbers
# Adding all integers from 1 up to n inclusive (range(1, n + 1)):

def sum_of_numbers(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

print(sum_of_numbers(5))
print(sum_of_numbers(10))
print(sum_of_numbers(100))

# 14. sum_of_odds
# Adding all odd numbers from 1 up to n inclusive

def sum_of_odds(n):
    total = 0
    for i in range(1, n + 1, 2):
        total += i
    return total

print(sum_of_odds(5))
print(sum_of_odds(10))

# 15. 15. sum_of_even
# Adding all even numbers from 1 up to n inclusive:

def sum_of_even(n):
    total = 0
    for i in range(2, n + 1, 2):
        total += i
    return total

print(sum_of_even(5))
print(sum_of_even(10))


# lEVEL # 2 

# 1. evens and odds

# Counts even and odd numbers from 0 upto a given positive integer

def evens_and_odds(n):
    evens = 0
    odds = 0
    for i in range(n + 1):
        if i % 2 == 0:
            evens += 1
        else:
            odds += 1
    return f"The number of odds are {odds}.\nThe number of evens are {evens}."

print(evens_and_odds(100))

# 2. factorials

# Returns the factorial of a whole number (n! = 1 \times 2 \times \dots \times n, and 0! = 1):

def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

print(factorial(5))
print(factorial(0))

# 3. is empty

# Checks wheather the given  parameter/list is empty:

def is_empty(data):
    return len(data) == 0

print(is_empty([]))
print(is_empty([1, 2, 3]))

# 4. Statistics Functions (calculate_mean, calculate_median, calculate_mode, calculate_range, calculate_variance, calculate_std)

# Functions that take a list of numbers and calculate mean, median, mode, range, variance, and standard deviation:

import math

def calculate_mean(nums):
    return sum(nums) / len(nums)

def calculate_median(nums):
    sorted_nums = sorted(nums)
    n = len(sorted_nums)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    return sorted_nums[mid]

def calculate_mode(nums):
    freq = {}
    for num in nums:
        freq[num] = freq.get(num, 0) + 1
    max_count = max(freq.values())
    modes = [k for k, v in freq.items() if v == max_count]
    return modes[0] if len(modes) == 1 else modes

def calculate_range(nums):
    return max(nums) - min(nums)

def calculate_variance(nums):
    mean = calculate_mean(nums)
    return sum((x - mean) ** 2 for x in nums) / len(nums)

def calculate_std(nums):
    return math.sqrt(calculate_variance(nums))

data = [10, 20, 20, 30, 40]
print("Mean:", calculate_mean(data))
print("Median:", calculate_median(data))
print("Mode:", calculate_mode(data))
print("Range:", calculate_range(data))
print("Variance:", calculate_variance(data))
print("Standard Deviation:", calculate_std(data))

# 5. 5. greet

# Greets a person by name, defaulting to "Guest" when no argument is passed:

def greet(name="Guest"):
    print(f"Hello, {name}!")

greet()
greet("Alice")

# 6. Create a function called show_args to take an arbitrary number of named arguments and print their names and values.

def show_args(**kwargs):
    formatted_pairs = [f"{key}: {value}" for key, value in kwargs.items()]
    print("Received: " + ", ".join(formatted_pairs))

show_args(name="Alice", age=30, city="New York")
show_args(name="Bob", pet="Fluffy, the bunny")

# Level # 3

# 1. is prime
# check wheather an integer is a prime number ( greater than 1 with no divisors other than 1 and itself):

import math

def is_prime(n):
    if not isinstance(n, int) or isinstance(n, bool) or n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limit = math.isqrt(n)
    for i in range(3, limit + 1, 2):
        if n % i == 0:
            return False
    return True

print(is_prime(2))
print(is_prime(17))
print(is_prime(18))
print(is_prime(1))

# 2. Unique list check (all- unique)

# checks if all items in a list are unique:

def all_unique(items):
    seen = set()
    for item in items:
        # Handle unhashable items like lists or dicts safely
        key = tuple(item) if isinstance(item, list) else item
        try:
            if key in seen:
                return False
            seen.add(key)
        except TypeError:
            if items.count(item) > 1:
                return False
    return True

print(all_unique([1, 2, 3, 4]))
print(all_unique([1, 2, 2, 4]))
print(all_unique(["a", "b", "c"]))

# 3. Same Data Type Check (same_data_type)
# Checks if all items in a non-empty list have the same data type (excluding bool from int so True and 1 are not treated as the same type):

def same_data_type(items):
    if len(items) <= 1:
        return True

    def effective_type(val):
        return bool if isinstance(val, bool) else type(val)

    first_type = effective_type(items[0])
    return all(effective_type(item) == first_type for item in items[1:])

print(same_data_type([1, 2, 3, 4]))
print(same_data_type([1, "two", 3]))
print(same_data_type([True, False]))

# 4. Valid Python Variable Check (is_valid_variable)
# ​Checks whether a string is a valid Python identifier and not a reserved keyword (True, False, None, for, class, etc.):

import keyword

def is_valid_variable(name):
    if not isinstance(name, str):
        return False
    return name.isidentifier() and not keyword.iskeyword(name)

print(is_valid_variable("first_name"))
print(is_valid_variable("first-name"))
print(is_valid_variable("1name"))
print(is_valid_variable("for"))

# 5. most_spoken_languages and most_populated_countries (countries-data.py)
# In the 30 Days of Python repository, countries-data.py stores a list named countries_data where each country is a dictionary containing keys such as 'name', 'languages', and 'population' (placed in a data folder next to your script, e.g., data/countries-data.py).

countries_data = [
    {"name": "China", "languages": ["Chinese"], "population": 1377422166},
    {"name": "India", "languages": ["Hindi", "English"], "population": 1295210000},
    {"name": "United States of America", "languages": ["English"], "population": 323947000},
    {"name": "Indonesia", "languages": ["Indonesian"], "population": 258705000},
    {"name": "Brazil", "languages": ["Portuguese"], "population": 206135893},
    {"name": "Pakistan", "languages": ["Urdu", "English"], "population": 194125062},
    {"name": "Nigeria", "languages": ["English"], "population": 186988000},
    {"name": "Bangladesh", "languages": ["Bengali"], "population": 161006790},
    {"name": "Russian Federation", "languages": ["Russian"], "population": 146599183},
    {"name": "Japan", "languages": ["Japanese"], "population": 126960000},
    {"name": "Mexico", "languages": ["Spanish"], "population": 122273473},
    {"name": "Philippines", "languages": ["English", "Filipino"], "population": 103242900},
    {"name": "Ethiopia", "languages": ["Amharic"], "population": 102403196},
    {"name": "Vietnam", "languages": ["Vietnamese"], "population": 92700000},
    {"name": "Egypt", "languages": ["Arabic"], "population": 91508084},
    {"name": "Germany", "languages": ["German"], "population": 81770900},
    {"name": "Iran", "languages": ["Persian (Farsi)"], "population": 79476300},
    {"name": "Turkey", "languages": ["Turkish"], "population": 79814871},
    {"name": "Democratic Republic of the Congo", "languages": ["French", "Lingala"], "population": 78736153},
    {"name": "Thailand", "languages": ["Thai"], "population": 65329000},
]


def most_spoken_languages(data, top_n=10):
    if top_n not in (10, 20):
        raise ValueError("top_n should be 10 or 20.")

    language_counts = {}
    for country in data:
        for lang in country.get("languages", []):
            language_counts[lang] = language_counts.get(lang, 0) + 1

    sorted_langs = sorted(
        language_counts.items(),
        key=lambda item: (-item[1], item[0])
    )
    return sorted_langs[:top_n]


def most_populated_countries(data, top_n=10):
    if top_n not in (10, 20):
        raise ValueError("top_n should be 10 or 20.")

    sorted_countries = sorted(
        data,
        key=lambda country: country.get("population", 0),
        reverse=True
    )
    return [
        {"country": c["name"], "population": c["population"]}
        for c in sorted_countries[:top_n]
    ]


print("Top 10 Spoken Languages:")
for lang, count in most_spoken_languages(countries_data, 10):
    print(f"{lang}: {count}")

print("\nTop 10 Most Populated Countries:")
for entry in most_populated_countries(countries_data, 10):
    print(f"{entry['country']}: {entry['population']}")

    


    


    

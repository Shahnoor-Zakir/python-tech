"""
Name : Shahnoor Zakir
Roll No : 5906

Topic of exercise  : List comprehension
Day  : 13
link :https://github.com/Asabeneh/30-Days-Of-Python/blob/master/13_Day_List_comprehension/13_list_comprehension.md
"""

# 1. Filter only negative and zero in the list using list comprehension
# numbers = [-4, -3, -2, -1, 0, 2, 4, 6]

numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
filtered_numbers = [num for num in numbers if num <= 0]
print(filtered_numbers)

# 2. Flatten the following list of  lists to a one-dimensional list
# list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened_list = [num for sublist in list_of_lists for num in sublist]
print(flattened_list)

# 3. Using list comprehension create the following list of tuples:
#[(0, 1, 0, 0, 0, 0, 0),
#(1, 1, 1, 1, 1, 1, 1),
#(2, 1, 2, 4, 8, 16, 32),
#(3, 1, 3, 9, 27, 81, 243),
#(4, 1, 4, 16, 64, 256, 1024),
#(5, 1, 5, 25, 125, 625, 3125),
#(6, 1, 6, 36, 216, 1296, 7776),
#(7, 1, 7, 49, 343, 2401, 16807),
#(8, 1, 8, 64, 512, 4096, 32768),
#(9, 1, 9, 81, 729, 6561, 59049),
#(10, 1, 10, 100, 1000, 10000, 100000)]

tuples_list = [(i, 1, i, i**2, i**3, i**4, i**5) for i in range(11)]
print(tuples_list)

# 4. Flatten the following list to a new list
# countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]

countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
flattened_countries = [
    [country.upper(), country[:3].upper(), capital.upper()]
    for sublist in countries
    for country, capital in sublist
]
print(flattened_countries)

# 5. Change the following list to a list of dictionaries:
# countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]

countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
countries_dict = [
    {'country': country.upper(), 'city': city.upper()}
    for sublist in countries
    for country, city in sublist
]
print(countries_dict)

# 6. Change the following list of lists to a list of concatenated strings
# names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]

names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
concatenated_names = [
    f"{first} {last}"
    for sublist in names
    for first, last in sublist
]
print(concatenated_names)

# 7. Write a lambda function which can solve a slope or y-intercept of linear functions
# For a linear function in slope-intercept form y = mx + b, given two points (x_1, y_1) and (x_2, y_2):
# Slope (m): m = \frac{y_2 - y_1}{x_2 - x_1}
# y-intercept (b): b = y - mx

# Slope (m) given two points: (x1, y1) and (x2, y2)
slope = lambda x1, y1, x2, y2: (y2 - y1) / (x2 - x1)

# y-intercept (b) given slope m and a point (x, y)
y_intercept = lambda m, x, y: y - m * x

# Example usage
m = slope(2, 3, 6, 11)
b = y_intercept(m, 2, 3)

print("Slope:", m)
print("y-intercept:", b)



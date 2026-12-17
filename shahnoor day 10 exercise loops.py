"""
Name : Shahnoor Zakir
Roll No : 5906

Topic of exercise  : Loops
Day  : 10
link :https://github.com/Asabeneh/30-Days-Of-Python/blob/master/10_Day_Loops/10_loops.md
"""
# Level # 1

# 1. Iterate 0 to 10 using a for loop, then do the same using a while loop

#(a) Using for loop

for i in range(11):
    print(i)

#(b)  Using while loop

i = 0

while i <= 10:
    print(i)
    i = i + 1

# 2. Iterate 10 to 0 using a for loop, then do the same using a while loop.

# (a) Using for loop  

for i in range(10, -1, -1):
    print(i)

# (b) Using for loop 

i = 10

while i >= 0:
    print(i)
    i = i - 1

# 3. Write a loop that makes seven calls to print(), so we get the following triangle:

# (a) Using for loop

for i in range(1, 8):
    print("#" * i)

# 4. By using nested loop

for i in range(8):
    for j in range(8):
        print("#", end=" ")
    print()

# 5. Print the multiplicatio pattern (0 to 10)

for i in range(11):
    print(f"{i} x {i} = {i * i}")

# 6. Iterate through the list and print out the items

tech_list = ['Python', 'Numpy', 'Pandas', 'Django', 'Flask']

for item in tech_list:
    print(item)

# 7. Iterate from 0 to 100 and print only even numbers

for num in range(101):
    if num % 2 == 0:
        print(num)

# 8. Iterate from 0 to 100 and print only odd numbers

for num in range(101):
    if num % 2 != 0:
        print(num)

# level # 2

# 1. Sum of all numbers from 0 to 100

total_sum = 0

for num in range(101):
    total_sum += num

print(f"The sum of all numbers is {total_sum}.")

# 2. Sum of all evens and sum of all odds from 0 to 100

even_sum = 0
odd_sum = 0

for num in range(101):
    if num % 2 == 0:
        even_sum += num
    else:
        odd_sum += num

print(f"The sum of all evens is {even_sum}. And the sum of all odds is {odd_sum}.")

# level # 3

# 1.  Countries containing the word 'land''

countries = [
    "Finland",
    "Iceland",
    "Ireland",
    "Marshall Islands",
    "Netherlands",
    "New Zealand",
    "Poland",
    "Solomon Islands",
    "Switzerland",
    "Thailand",
    "Canada",
    "Brazil",
]

land_countries = []
for country in countries:
    if "land" in country.lower():
        land_countries.append(country)

print(land_countries)

# 2. Reverse the fruit list using a loop

fruits = ['banana', 'orange', 'mango', 'lemon']
reversed_fruits = []

for i in range(len(fruits) - 1, -1, -1):
    reversed_fruits.append(fruits[i])

print(reversed_fruits)

# 3. Working with countries_ data ( self- contained code)

countries_data = [
    {"name": "China", "population": 1377422166, "languages": ["Chinese"]},
    {"name": "India", "population": 1295210000, "languages": ["Hindi", "English"]},
    {"name": "United States of America", "population": 323947000, "languages": ["English"]},
    {"name": "Indonesia", "population": 258705000, "languages": ["Indonesian"]},
    {"name": "Brazil", "population": 206135893, "languages": ["Portuguese"]},
    {"name": "Pakistan", "population": 194125062, "languages": ["English", "Urdu"]},
    {"name": "Nigeria", "population": 186988000, "languages": ["English"]},
    {"name": "Bangladesh", "population": 161006790, "languages": ["Bengali"]},
    {"name": "Russian Federation", "population": 146599183, "languages": ["Russian"]},
    {"name": "Japan", "population": 126960000, "languages": ["Japanese"]},
    {"name": "France", "population": 66710000, "languages": ["French"]},
    {"name": "Germany", "population": 81770900, "languages": ["German"]},
    {"name": "Spain", "population": 46438422, "languages": ["Spanish"]},
]

# i. Total number of languages in the data
unique_languages = set()
for country in countries_data:
    for language in country["languages"]:
        unique_languages.add(language)

print("i. Total number of languages:", len(unique_languages))

# ii. Ten most spoken languages from the data
language_counts = {}
for country in countries_data:
    for language in country["languages"]:
        language_counts[language] = language_counts.get(language, 0) + 1

sorted_languages = sorted(language_counts.items(), key=lambda x: x[1], reverse=True)
top_10_languages = [(count, lang) for lang, count in sorted_languages[:10]]
print("ii. Ten most spoken languages:", top_10_languages)

# iii. Ten most populated countries in the world
sorted_by_population = sorted(countries_data, key=lambda x: x["population"], reverse=True)
top_10_populated = [
    {"country": c["name"], "population": c["population"]}
    for c in sorted_by_population[:10]
]
print("iii. Ten most populated countries:")
for item in top_10_populated:
    print(item)














 
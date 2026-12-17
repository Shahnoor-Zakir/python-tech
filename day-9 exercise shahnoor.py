"""
Name : Shahnoor Zakir
Roll No : 5906

Topic of exercise  : Conditionals
Day  : 9
link : https://github.com/Asabeneh/30-Days-Of-Python/blob/master/09_Day_Conditionals/09_conditionals.md
"""
# Level # 1

# 1. Check age for driving
age = int(input("Enter your age: "))

if age >= 18:
    print("You are old enough to learn to drive.")
else:
    years = 18 - age
    print(f"You need {years} more years to learn to drive.")

# 2. Compare my age and your age
my_age = 25
your_age = int(input("Enter your age:"))

if your_age > my_age:
    difference = your_age - my_age
    if difference == 1:
        print("You are 1 year older than me.")
    else:
        print(f"You are {difference} years older than me.")

elif your_age < my_age:
    difference = my_age -your_age
    if difference == 1:
        print("I am 1 year older than you.")
    else:
        print(f"I am {difference} years older than you.")

else:
    print("We are the same age.")


# 3. Compare two numbers
a = int(input("Enter number one: "))  
b = int(input("Enter number two: "))

if a > b:
    print(a,"is greater than",b)

elif a < b:
    print(a, "is smaller than",b)

else:
    print(a,"is equal to",b)


# Level # 2
#  1. Give grades to students according to scores

# Grading criteria:

# 90-100 = A
# 80-89 = b
# 70-79 = C
# 60-69 = D
# 0-59 = F 

score = int(input("Enter your score:"))

if score >= 90 and score <= 100:
    print("Grade A")
elif score >= 80:
    print("Grade B")
elif score >= 70:
    print("Grade C")
elif score >= 60:
    print("Grade D")
elif score >= 0:
    print("Grade F")
else:
    print("Invalid score")


# 2. Find the season according to the month
# Conditions

# September,October,November = Autumn
# December, January, February = Winter
# March, April, May = Spring
# June, July, August = Summer

month = input(" Enter month:").capitalize()

if month == "September" or month == "October" or month == "November":
    print("Autumn")
elif month == "December" or month == "January" or month == "February":
    print("Winter")
elif month == "March" or month == "April" or month == "May":
    print("Spring")
elif month == "June" or month == "July" or month == "August":
    print("Summer")
else:
    print("Invlid month") 



# 3. Check fruit in the list

# Given list:
# fruits = ['banana','orange','mango','lemon']

fruits = ['banana','orange','mango','lemon']

fruit = input("Enter a fruit: ")

if fruit in fruits:
    print("This fruit already exists in the list.")
else:
    fruits.append(fruit)
    print("Modified list:",fruits)


# level # 3


# 1. Check skills key and print middle skills
person = { 
    'skills' :['Python', 'HTML', 'CSS','Javascript', 'SQL']
}
if 'skills' in person:
    skills = person['skills']
    middle = len(skills) // 2
    print(skills[middle])

# 2. Check python skill and print all skills
if 'skills' in person:
    if 'Python' in person['skills']:
        print(person['skills'])



# 3. Check the person's developer skills
person ={
    'first_name':'Asabeneh',
    'last_name':'Yetayeh',
    'age':250,
    'country':'Finland',
    'is_married': True,
    'skills': ['Javascript', 'React','Node', 'MongoDB', 'Python']
}

skills = person['skills']

if 'Javascript' in skills and 'React' in skills:
    print("He is a front end developer")
elif 'Node' in skills and 'Python' in skills and 'MongoDB' in skills:
    print("He is a backend developer")
elif 'React' in skills and 'Node' in skills and 'MongoDB' in skills:
    print("He is a fullstack developer")
else:
    print("Unknown title")  


# 4. Check marriage and country

if person['is_married'] == True and person['country'] == 'Finland':
    print(person['first_name'],
    person['last_name'],
    "lives in", person['country'],
    ". He is married.")
else:
    print("Condition is not satisfied.")

 

     









   






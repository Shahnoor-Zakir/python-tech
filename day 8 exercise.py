"""
Name : Shahnoor Zakir
Roll No : 5906

Topic of exercise  : Dictionaries
Day  : 8
link : https://github.com/Asabeneh/30-Days-Of-Python/blob/master/08_Day_Dictionaries/08_dictionaries.md
"""


""" 1: Create an empty dictionary called dog"""
dog = { }
print (dog) 


""" 2: Add name, color, breed, legs, age to the dog dictionary"""
dog ={ }

dog["name"]="Tommy"
dog["color"]="Black"
dog["breed"]="German Shepherd"
dog["legs"]="4"
dog["age"]="3"

print(dog)


""" 3: Create a student dictionary and add the given keys"""
student = {
    "first_name":"Ali",
    "last_name":"Khan",
    "gender":"Male",
    "age":20,
    "marital_status":"Single",
    "skills":["Python","Java"],
    "country":"Pakistan",
    "city":"Islamabad",
    "address":"Blue Area"
}

print(student)


""" 4: Get the length of the student dictionary"""

print(len(student))


""" 5: Get the value of skills and check its data type"""

print(student["skills"])
print(type(student["skills"]))


""" 6: Modify the skills value by adding one or two skills"""

student["skills"].append("C++")
student["skills"].append("HTML")

print(student["skills"])


""" 7: Get the dictionary keys as a list"""

print(list(student.keys()))


""" 8: Get the dictionary values as a list"""

print(list(student.values()))


""" 9: Change the dictionary to a list of tuples using items() method"""

print(list(student.values()))


""" 10: Delete the dictionary to a list of tuples using items()method"""

del student["age"]

print(student)


""" 11: Delete one of the dictionaries"""

del dog

print("Dog dictionary deleted")




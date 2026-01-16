#Create a dictionary of 5 countries and their capitals. Print it
countries = {
    "India": "New Delhi",
    "USA": "Washington",
    "France": "Paris",
    "Germany": "Berlin",
    "Italy": "Rome"
}
print(countries)
#Access the capital of "India"
countries = {
    "India": "New Delhi",
    "USA": "Washington",
    "France": "Paris",
    "Germany": "Berlin",
    "Italy": "Rome"
}

print(countries["India"])
#Add a new key-value pair "Japan": "Tokyo"
countries = {
    "India": "New Delhi",
    "USA": "Washington",
    "France": "Paris",
    "Germany": "Berlin",
    "Italy": "Rome"
}
countries["Japan"] = "Tokyo"
print(countries)
#Update the capital of "USA" from "Washington" to "New York"
countries = {
    "India": "New Delhi",
    "USA": "Washington",
    "France": "Paris",
    "Germany": "Berlin",
    "Italy": "Rome"
}
countries["USA"] = "New York"
print(countries
#Delete the key "France" using del
countries = {
    "India": "New Delhi",
    "USA": "Washington",
    "France": "Paris",
    "Germany": "Berlin",
    "Italy": "Rome"
}
del countries["France"]
print(countries)
#Create a dictionary of students and marks. Print all student names
students = {
    "Rahul": 85,
    "Anita": 90,
    "Aman": 78
}
print(students.keys())
#Print all marks.
students = {
    "Rahul": 85,
    "Anita": 90,
    "Aman": 78
}
print(students.values())
#Print all key-value pairs.
students = {
    "Rahul": 85,
    "Anita": 90,
    "Aman": 78
}
print(students.items())
#Access the value of "Rahul" safely
students = {
    "Rahul": 85,
    "Anita": 90,
    "Aman": 78
}
#Add multiple key-value pairs using update()
students = {
    "Rahul": 85,
    "Anita": 90
}
students.update({"Neha": 88, "Rohit": 92})
print(students)
#Remove "Germany" using pop().

countries = {
    "India": "New Delhi",
    "USA": "Washington",
    "Germany": "Berlin",
    "Italy": "Rome"
}
countries.pop("Germany")
print(countries)
#Pop a non-existing key using pop() with default value
countries = {
    "India": "New Delhi",
    "USA": "Washington"
}
result = countries.pop("Spain", "Key Not Found")
print(result)
#Remove all elements using clear()
countries = {
    "India": "New Delhi",
    "USA": "Washington"
}
countries.clear()
print(countries)
#Create a dictionary, copy it, update the copy
original = {
    "a": 1,
    "b": 2
}
copy_dict = original.copy()
copy_dict["c"] = 3

print("Original:", original)
print("Copy:", copy_dict)
#Count the frequency of words in a sentence#
sentence = "python is easy and python is powerful"
words = sentence.split()

frequency = {}

for word in words:
    frequency[word] = frequency.get(word, 0) + 1

print(frequency)
#Store product names and prices. Print products costing more than 100
products = {
    "Pen": 10,
    "Book": 120,
    "Bag": 800,
    "Notebook": 90
}
for product, price in products.items():
    if price > 100:
        print(product, price)
#Check if "Apple" exists as a key in a dictionary

fruits = {
    "Apple": 50,
    "Banana": 30,
    "Orange": 40
}

if "Apple" in fruits:
    print("Apple exists")
else:
    print("Apple does not exist")

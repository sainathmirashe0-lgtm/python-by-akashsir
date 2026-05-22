print("========== PYTHON VARIABLES ALL TYPES ==========\n")

# ----------------------------------------------------------
# 1. INTEGER VARIABLE (int)
# ----------------------------------------------------------

age = 25
marks = 90
negative_num = -10

print("1. INTEGER VARIABLES")
print(age)           # Output: 25
print(marks)         # Output: 90
print(negative_num)  # Output: -10
print(type(age))     # Output: <class 'int'>
print()


# ----------------------------------------------------------
# 2. FLOAT VARIABLE (float)
# ----------------------------------------------------------

price = 99.99
temperature = -12.5

print("2. FLOAT VARIABLES")
print(price)              # Output: 99.99
print(temperature)        # Output: -12.5
print(type(price))        # Output: <class 'float'>
print()


# ----------------------------------------------------------
# 3. STRING VARIABLE (str)
# ----------------------------------------------------------

name = "Akash"
city = 'Pune'

print("3. STRING VARIABLES")
print(name)               # Output: Akash
print(city)               # Output: Pune
print(type(name))         # Output: <class 'str'>
print()


# ----------------------------------------------------------
# 4. BOOLEAN VARIABLE (bool)
# ----------------------------------------------------------

is_admin = True
is_logged_in = False

print("4. BOOLEAN VARIABLES")
print(is_admin)           # Output: True
print(is_logged_in)       # Output: False
print(type(is_admin))     # Output: <class 'bool'>
print()


# ----------------------------------------------------------
# 5. COMPLEX VARIABLE (complex)
# ----------------------------------------------------------

complex_num = 2 + 3j

print("5. COMPLEX VARIABLE")
print(complex_num)            # Output: (2+3j)
print(type(complex_num))      # Output: <class 'complex'>
print()


# ----------------------------------------------------------
# 6. LIST VARIABLE (list)
# ----------------------------------------------------------

fruits = ["Apple", "Banana", "Mango"]

print("6. LIST VARIABLE")
print(fruits)                 # Output: ['Apple', 'Banana', 'Mango']
print(fruits[0])              # Output: Apple
print(type(fruits))           # Output: <class 'list'>

# Modify list
fruits[1] = "Orange"

print(fruits)                 # Output: ['Apple', 'Orange', 'Mango']
print()


# ----------------------------------------------------------
# 7. TUPLE VARIABLE (tuple)
# ----------------------------------------------------------

colors = ("Red", "Green", "Blue")

print("7. TUPLE VARIABLE")
print(colors)                 # Output: ('Red', 'Green', 'Blue')
print(colors[1])              # Output: Green
print(type(colors))           # Output: <class 'tuple'>
print()


# ----------------------------------------------------------
# 8. SET VARIABLE (set)
# ----------------------------------------------------------

numbers = {1, 2, 3, 4, 4}

print("8. SET VARIABLE")
print(numbers)                # Output: {1, 2, 3, 4}
print(type(numbers))          # Output: <class 'set'>
print()


# ----------------------------------------------------------
# 9. DICTIONARY VARIABLE (dict)
# ----------------------------------------------------------

student = {
    "name": "Akash",
    "age": 25,
    "course": "Python"
}

print("9. DICTIONARY VARIABLE")
print(student)

# Output:
# {'name': 'Akash', 'age': 25, 'course': 'Python'}

print(student["name"])        # Output: Akash
print(type(student))          # Output: <class 'dict'>
print()


# ----------------------------------------------------------
# 10. NONE VARIABLE (NoneType)
# ----------------------------------------------------------

data = None

print("10. NONE VARIABLE")
print(data)                   # Output: None
print(type(data))             # Output: <class 'NoneType'>
print()


# ----------------------------------------------------------
# 11. MULTIPLE VARIABLE ASSIGNMENT
# ----------------------------------------------------------

x, y, z = 10, 20, 30

print("11. MULTIPLE VARIABLE ASSIGNMENT")
print(x, y, z)                # Output: 10 20 30
print()


# ----------------------------------------------------------
# 12. SAME VALUE TO MULTIPLE VARIABLES
# ----------------------------------------------------------

a = b = c = 100

print("12. SAME VALUE ASSIGNMENT")
print(a)                      # Output: 100
print(b)                      # Output: 100
print(c)                      # Output: 100
print()


# ----------------------------------------------------------
# 13. VARIABLE REASSIGNMENT
# ----------------------------------------------------------

city = "Pune"

print("13. VARIABLE REASSIGNMENT")
print(city)                   # Output: Pune

city = "Mumbai"

print(city)                   # Output: Mumbai
print()


# ----------------------------------------------------------
# 14. DYNAMIC TYPING
# ----------------------------------------------------------

value = 10

print("14. DYNAMIC TYPING")
print(value)                  # Output: 10
print(type(value))            # Output: <class 'int'>

value = "Python"

print(value)                  # Output: Python
print(type(value))            # Output: <class 'str'>
print()


# ----------------------------------------------------------
# 15. TYPE CONVERSION
# ----------------------------------------------------------

num = "100"

converted_num = int(num)

print("15. TYPE CONVERSION")
print(converted_num)          # Output: 100
print(type(converted_num))    # Output: <class 'int'>
print()


# ----------------------------------------------------------
# 16. VARIABLE MEMORY ADDRESS
# ----------------------------------------------------------

number = 10

print("16. MEMORY ADDRESS")
print(id(number))

# Output:
# Different systems show different addresses
print()


# ----------------------------------------------------------
# 17. GLOBAL VARIABLE
# ----------------------------------------------------------

message = "Hello Python"

def display():
    print(message)

print("17. GLOBAL VARIABLE")
display()                     # Output: Hello Python
print()


# ----------------------------------------------------------
# 18. LOCAL VARIABLE
# ----------------------------------------------------------

def student_info():
    student_name = "Rahul"
    print(student_name)

print("18. LOCAL VARIABLE")
student_info()                # Output: Rahul
print()


# ----------------------------------------------------------
# 19. VARIABLE SWAP
# ----------------------------------------------------------

a = 10
b = 20

print("19. BEFORE SWAP")
print(a, b)                   # Output: 10 20

a, b = b, a

print("AFTER SWAP")
print(a, b)                   # Output: 20 10
print()


# ----------------------------------------------------------
# 20. CONSTANT VARIABLE
# ----------------------------------------------------------

PI = 3.14159

print("20. CONSTANT VARIABLE")
print(PI)                     # Output: 3.14159
print()


# ----------------------------------------------------------
# 21. USER INPUT VARIABLE
# ----------------------------------------------------------

# Uncomment below code to test

# user_name = input("Enter your name: ")
# print(user_name)

# Output Example:
# Akash


# ----------------------------------------------------------
# END
# ----------------------------------------------------------

print("========== ALL VARIABLE TYPES COMPLETED ==========")

# Output:
# ========== ALL VARIABLE TYPES COMPLETED ==========
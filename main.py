name = "HYZ"
age = 21
post = """
Hello
blah blah

heha hehaheha
"""
print(name)
print(age)
print(post)
print("*" * 30)

# Escape sequent
nn = 'Hello, "Sammy"'
print(nn)

cc = "i'm"
print(cc)
print("*" * 30)

# Formatted String aka String literal
name = "HYZ"
print(f"My name iss {name} and {age} years old")
print("*" * 30)

# String Method
name = "Alice"
age = 37
cc = "I'm"
print("name is {0} and age is {1}. {2} so beautiful".format(name, age, cc))
print(
    "name is {name} and age is {age}. {cc} so beautiful".format(
        name=name, age=age, cc=cc
    )
)
print("*" * 30)

# number and Calculations
x = 30
y = 50

print(x + y)
print(x - y)
print(x * y)
print(x / y)
print(x % y)
print("==============================")
print(y + x)
print(y - x)
print(y * x)
print(y / x)
print(y % x)

num = 2.484843 * 9
print(num)
print("{:.2f}".format(num))
print("*" * 30)

# Type convension
# explicit type convension
# auto => implict
num = "10"
print(num)
print(int(num) + 20)
print(num + str(20))
print("*" * 30)

# Comparsion Operator
a = 40
b = 70
print(a > b)
print(a < b)
print(a == b)
print(a != b)
a = 20
b = 20
print(a >= b)
print(a <= b)
print("*" * 30)

#Conditional statement
isMarried = True
if isMarried == True:
    print("Married")
else:
    print("Not Married")
print("*" * 30)

#Tenary Operator
isAdult = True
status = "Adult" if isAdult else "Minor"
print(status)

isAdult = False
status = "Adult" if isAdult else "Minor"
print(status)
print("*" * 30)

isAdult = False
status = "Adult" if isAdult else "Minor"
print(status)
print("*" * 30)

# Logical operators and or and not
x = 20
y = 60
# logical operator
# and, or, and not
# and => only all values true it works
# or => even a values true it works
# not => it works when the value is false
print("AND Operator")
print(x > 30 and y >= 20)

print("OR Operator")
print(x > 30 or y >= 20)

print("NOT Operator")
print(not x > 30)
print("*" * 30)

# Short circuit evaluation and operands
is_rainy = False
# or, and
# False or True
# reduce operation time
print(is_rainy or True)
print(is_rainy and True and False)
print(bool(0 and True and 10 > 5))
print("*" * 30)

# If else if else conditional statement
is_sunny = True
temperature = 25

if is_sunny and temperature < 30:
    print("Today Weather is so good")
elif is_sunny and temperature > 30:
    print("Today Weather is so hot")
else:
    print("Today weather is not good")
print("*" * 30)

# Nested conditional statement
age = 21
has_license = True

if age > 20:
    if has_license:
        print("You CAN drive")
    else:
        print("You CANNOT drive")
else:
    print("You are TOO YOUNG to drive")
print("*" * 30)

# For Loop
name = "Alice Wu"
      # 01234567
print(name[0])
print("===")

for letter in name:
    print(letter)

for index, letter in enumerate(name):
    print(index, letter)

for letter in range(0, 11):
    print(letter)
print("*" * 30)

# While Loop
count = 0

while count < 10:
    count = count + 1
    if(count == 5):
        print("not count : ", count)
        continue
    print(count)
print("================")
num = 0
while num < 10:
    num = num + 1
    if(num == 5):
        print("not count : ", num)
        break
    print(num)
print("*" * 30)

# Infinite Loop
code = True
while code == True:
    print("Correct")
    code = False
print("*" * 30)

# Nested Loop
for x in range(1, 10):
    for y in range(1, x):
            print(x, y)
print("*" * 30)

# Exception handling
try:
    print(10/0)
    # database error -> error
except Exception as e:
    print(e)
    # db exception -> db is wrong
finally:
    print("Done!")
    # close the db connection
print("*" * 30)
    
# Multiple exception handling
try:
    # 10/0 # ZeroDivisionError
    # int("Hello")
    None/0
except ZeroDivisionError:
    print("Cannot Divide by Zero")
except ValueError:
    print("Cannot change string to int")
except Exception as e:
    print(f"ERROR! {e}")

try:
    10/0
except (ZeroDivisionError,ValueError):
    print("Cannot Divide by Zero")
    print("Cannot change string to int")
except Exception as e:
    print(f"ERROR! {e}")
print("*" * 30)

# Raising custom exception -> ExceptionType Raise
# raise ValueError("Value is Wrong")

try:
    age = int(input("Enter your age : "))
    if age <= 18:
        raise ValueError("Your age is too young")
except ValueError as e:
    print(f"Value is not correct, {e}")
print("*" * 30)

# User defined function
def greet():
    print("Hello, World!")

greet() # User defined functions
print("*" * 30)

# Function arguments and paramenters
def greet(name):
    print(f"Hello, {name}")

greet("Lia")

def loop_size(total_count):
    print(total_count)
    count = 0
    while count < total_count:
        print(count)
        count = count +1
loop_size(10)
print("*" * 30)

# Lambda function
greeting = lambda: print("Hello World")

greeting()
print("*" * 30)

# Default arguments
def gree(name = "User"):
    print(f"Hello, {name}")
gree()
gree("JJ")
print("*" * 30)

# Arbitrary positional arguments args
# list of args
def gr(*args):
    print("Hello, World")
    print(args)
    print(args[0])
    print(args[1])
    print(args[2])
    print(args[3])
    print(args[4])
    # print(args[5])
    print(len(args)) # 5 = 0 -> 4
gr("Hello", "Hola", "你好", "こんにちは", "မဂ်လာပါ")
print("*" * 30)

# Arbitrary keyword arguments
# kwargs -> keyword arguments
def greeee(**args):
    print(args)

greeee(
    name = "HYZ",
    age = 21
)
print("*" * 30)

# Return value
# num = int("10")
# print(type(num))
def get_my_age():
    return 21

print(get_my_age()) # expression
x = lambda : 26
print(x())
print("*" * 30)

# Nested functions
def greet1():
    def say_my_name():
        print("HHYYZZ")
    print("HELLO")
    say_my_name()

greet1()
# say_my_name() # scope
print("*" * 30)
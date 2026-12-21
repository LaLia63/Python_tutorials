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
print("*******************")

# Escape sequent
nn = 'Hello, "Sammy"'
print(nn)

cc = "i'm"
print(cc)
print("*******************")

# Formatted String aka String literal
name = "HYZ"
print(f"My name iss {name} and {age} years old")
print("*******************")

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
print("*******************")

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
print("*******************")

# Type convension
# explicit type convension
# auto => implict
num = "10"
print(num)
print(int(num) + 20)
print(num + str(20))
print("*******************")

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
print("*******************")

#Conditional statement
isMarried = True
if isMarried == True:
    print("Married")
else:
    print("Not Married")
print("*******************")

#Tenary Operator
isAdult = True
status = "Adult" if isAdult else "Minor"
print(status)

isAdult = False
status = "Adult" if isAdult else "Minor"
print(status)
print("*******************")

isAdult = False
status = "Adult" if isAdult else "Minor"
print(status)
print("*******************")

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
print("*******************")

# Short circuit evaluation and operands
is_rainy = False
# or, and
# False or True
# reduce operation time
print(is_rainy or True)
print(is_rainy and True and False)
print(bool(0 and True and 10 > 5))
print("*******************")

# If else if else conditional statement
is_sunny = True
temperature = 25

if is_sunny and temperature < 30:
    print("Today Weather is so good")
elif is_sunny and temperature > 30:
    print("Today Weather is so hot")
else:
    print("Today weather is not good")
print("*******************")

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
print("*******************")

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
print("*******************")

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
print("*******************")

# Infinite Loop
code = True
while code == True:
    print("Correct")
    code = False
print("*******************")

# Nested Loop
for x in range(1, 10):
    for y in range(1, x):
            print(x, y)
print("*******************")
name = "HZ"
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
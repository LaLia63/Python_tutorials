st_name = input("Enter Student name : ")
st_age = int(input("Enter Student age : "))

Math_mark = int(input(f"Enter {st_name}'s Math mark : "))
if Math_mark > 100 or Math_mark < 0:
    Math_mark = int(input(f"Math mark must be between 0 and 100 : "))

English_mark = int(input(f"Enter {st_name}'s English mark : "))
if English_mark > 100 or English_mark < 0:
    English_mark = int(input(f"English mark must be between 0 and 100 : "))

Java_mark = int(input(f"Enter {st_name}'s Java mark : "))
if Java_mark > 100 or Java_mark < 0:
    Java_mark = int(input(f"Java mark must be between 0 and 100 : "))

Python_mark = int(input(f"Enter {st_name}'s Python mark : "))
if Python_mark > 100 or Python_mark < 0:
    Python_mark = int(input(f"Python mark must be between 0 and 100 : "))

total_Mark = Math_mark + English_mark + Java_mark + Python_mark
percentage = (total_Mark / 400) * 100

if percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >=50:
    grade = "D"
else:
    grade = "F"

if grade == "A" or grade == "B":
    status = "Pass with Distinction"
elif grade == "C" or grade == "D":
    status = "Pass"
else:
    status = "Fail"

print("\n========== STUDENT REPORT ==========")
print(f"Student name: {st_name}")
print(f"Student age: {st_age}")
print(f"Math: {Math_mark}")
print(f"English: {English_mark}")
print(f"Java: {Java_mark}")
print(f"Python: {Python_mark}")
print(f"Total marks: {total_Mark}/400")
print(f"Percentage: {percentage:.2f}%")
print(f"Grade: {grade}")
print(f"Exam status: {status}")
print("====================================")
import fa_console
from student import calc_avg, calc_max, calc_min, check_status

name = input("اسم دانشجو را وارد کنید")
grades_text = input("نمرات را وارد کنید بین انها کاما قرار دهید")
grades = []
parts = grades_text.split(",")

for part in parts:
    number = float(part)
    grades.append(number)


average = calc_avg(grades)
maximum = calc_max(grades)
minimum = calc_min(grades)
result = check_status(average)


print("student:", name)
print("ave:", average)
print("max:", maximum)
print("min:", minimum)
print("status:", result)
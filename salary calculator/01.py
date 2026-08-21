name = (input("Enter employee name: "))
age = int(input("Enter employee age: "))
salary = float(input("Enter basic salary: "))

if age < 40:
    hra = salary * 5 / 100
    da = salary * 10 / 100

elif age >=40 and age<=50:
    hra = salary * 7 / 100
    da = salary * 12 / 100
else:
    hra = salary * 5 / 100
    da = salary * 10 / 100

total_salary = salary + hra + da
print("\nEmployee Name:", name)
print("Basic Salary:", salary)
print("HRA:", hra)
print("DA:", da)
print("Total Salary:", total_salary)
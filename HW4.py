# #HW_4_Tamar_Sadzaglishvili
# #1.
#
weight = input("Enter your weight(kg): ")
height = input("Enter your height(m): ")
BMI = float(weight) / (float(height) ** 2)

if BMI < 19 :
    print("You are underweight")
elif BMI <= 25:
    print("You are normal weight")
else :
    print("You are overweight")

# #2.
a = float(input("Enter the first numeber: "))
b = float(input("Enter the second number: "))
operator = input("Enter an arithmetic operator(+, -, *, / or % : ")

if operator == "+":
    print(a + b)
elif operator == "-":
    print(a - b)
elif operator == "*":
    print(a * b)
elif operator == "/":
    if b == 0:
        print("Can't Divide by zero")
    else:
        print(a / b)
elif operator == "%":
    print(a % b)
else:
    print("Invalid operator")

#3
a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))
c = float(input("Enter the third number: "))

if a == b or a==c or b==c:
    print("Enter different numbers")
elif a > b and a > c:
    print(f"{a} is the greatest number")
elif b > a and b > c:
    print(f"{b} is the greatest number")
else:
    print(f"{c} is the greatest number")






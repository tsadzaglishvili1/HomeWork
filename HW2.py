# # HW2 (Tamar Sadzaglishvili)
# # 1.
import math

a = int(input("Please enter a number:" ))
b = int(input("Please enter a number:" ))

hypotenuse = math.sqrt(a**2 + b**2)
area = a*b/2
print("The hypotenuse is ",hypotenuse)
print("The area is ",area)

# 2.
inp = int(input("Enter the number of seconds: "))

hours = inp // 3600
minutes = inp % 3600 // 60
seconds = inp % 60

print (hours, "hours,", minutes, "minutes,", seconds, "seconds")


# #HW5(Tamar_Sadzaglishvili)
# #1.
# import random
# #
# # a = int(input("please enter a number:"))
# # b = 1
# # for i in range(1, a + 1):
# #     b = b * i
# #
# # print(b)
#
# #2.
#
# # 2. Guessing Game
#
# number = random.randint(1, 100)
# lives = 5
#
# while lives > 0:
#     guess = int(input("Please enter a number: "))
#
#     if guess == number:
#         print("You won!")
#         break
#
#     elif guess < number:
#         print("The number is higher.")
#
#     else:
#         print("The number is lower.")
#
#     lives = lives - 1
#     print("Lives left:", lives)
#
# if lives == 0:
#     print("You lost!")
#     print("The correct number was:", number)

#3.

amount = 50

print("Amount to pay:", amount, "GEL")

while amount > 0:
    money = int(input("Insert a banknote (5, 10 or 20): "))

    if money != 5 and money != 10 and money != 20:
        print("Please insert a valid banknote!")
    else:
        amount -= money

        if amount > 0:
            print("Remaining amount:", amount, "GEL")
        else:
            print("Your change is:", abs(amount), "GEL")
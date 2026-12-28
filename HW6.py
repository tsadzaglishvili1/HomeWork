#HW6(Tamar_Sadzaglishvili)
#1.

lst = [1, 2, 3, 4, 5, 6]
Sum = 0
count = 0
for i in lst:
    Sum += i
    count += 1
    avg = Sum / count
print(f"sum: {Sum}")
print(f"Average: {avg}")

#2.

lst = ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1]

i = 0
while i < len(lst):
    if lst[i] in lst[:i] :
        lst.pop(i)
    else:
        i += 1
print(lst)

#3.

import random

lst = []
lst2 = []
for i in range(10):
    lst.append(random.randint(-50, 50))
for i in lst:
    if i%2 == 0:
        lst2.append(i)
print(f"full list: {lst}")
print(f"evens list: {lst2}")

#4

persons = [
    ['Kelly', 'Simpson', 26],
    ['Erika', 'Stephens', 24],
    ['Cheryl', 'Dunn', 30],
    ['Amy', 'Larsen', 49],
    ['Christine', 'Gordon', 23],
    ['Monica', 'Huff', 38],
    ['David', 'Nixon', 36],
    ['Cindy', 'Escobar', 41],
    ['Cindy', 'White', 33],
    ['Joel', 'Hall', 43],
    ['Steven', 'Winters', 28],
    ['Alex', 'Cole', 68],
    ['Alex', 'Smith', 32],
    ['Alex', 'White', 42],
    ['Brittany', 'Thompson', 18],
    ['Ernest', 'Young', 43],
    ['Traci', 'Wells', 38],
    ['Andrew', 'Flores', 61],
    ['Christopher', 'Lewis', 29],
    ['Kevin', 'Willis', 57],
    ['Kayla', 'Lucas', 28],
    ['Michelle', 'Rush', 43],
    ['Thomas', 'Mason', 37]
]

while True:
    name = input("Enter name: ")

    if name.lower() == "stop":
        break

    for i in persons:
        if name == i[0]:
            surname = input("Enter surname: ")

            if surname.lower() == "stop":
                break

            if surname == i[1]:
                print("Age:", i[2])
            else:
                print("Surname not found")

            break

    else:
        print("Name not found")


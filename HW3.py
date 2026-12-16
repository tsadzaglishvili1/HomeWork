#HW3(Tamar_Sadzaglishvili)

#1

sentence = "Python is an interesting programming language"

print(len(sentence)) #45
print(sentence[:10])
print(sentence[-10:])
print((sentence.replace("interesting","powerful")).lower())
print((sentence.replace("interesting","powerful")).upper())

#2

name = input("Please enter your name: ")
surname = input("Please enter your surname: ")
age = input("Please enter your age: ")
city = input("Please enter your city: ")
favorite_language = input("Please enter your favorite language: ")
hobby = input("Please enter your hobby: ")

print("========== MY PROFILE ==========")
print()
print(f"Name: {name} {surname}")
print(f"Age: {age}")
print(f"City: {city}")
print(f"Favorite programming language: {favorite_language}")
print(f"Hobby: {hobby}")
print()
print("================================")




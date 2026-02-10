#Mini project - 13. Password Strength Checker
# password = input("Enter password: ")

# has_digit = False
# has_special = False
# special_chars = "!@#$%^&*()_+-="

# for ch in password:
#     if ch.isdigit():
#         has_digit = True
#     if ch in special_chars:
#         has_special = True

# if len(password) >= 8 and has_digit and has_special:
#     print("Strong Password")
# else:
#     print("Weak Password")

#Mini project - 14 Electricity Bill Calculator
# units = int(input("Enter units consumed: "))
# bill = 0

# if units <= 100:
#     bill = units * 1
# elif units <= 200:
#     bill = 100 * 1 + (units - 100) * 2
# else:
#     bill = 100 * 1 + 100 * 2 + (units - 200) * 3

# print("Electricity Bill: ₹", bill)

#Mini project 15. Quiz Application
# score = 0

# print("Q1: Capital of India?")
# if input().lower() == "delhi":
#     score += 1

# print("Q2: 5 + 3 = ?")
# if input() == "8":
#     score += 1

# print("Q3: Python is a ___ language?")
# if input().lower() == "programming":
#     score += 1

# print("Your Score:", score)

#Mini Project : 16 - Bank Account System
# balance = 0

# while True:
#     print("1.Deposit 2.Withdraw 3.Balance 4.Exit")
#     choice = int(input("Enter choice: "))

#     if choice == 1:
#         balance += int(input("Amount: "))
#     elif choice == 2:
#         amt = int(input("Amount: "))
#         if amt <= balance:
#             balance -= amt
#         else:
#             print("Insufficient balance")
#     elif choice == 3:
#         print("Balance:", balance)
#     else:
#         break

#Mini Project : 17 - Word Counter Tool
# text = input("Enter paragraph: ")

# words = len(text.split())
# vowels = 0

# for ch in text.lower():
#     if ch in "aeiou":
#         vowels += 1

# print("Words:", words)
# print("Vowels:", vowels)
# print("Characters:", len(text))

#Mini Project : 18 - Prime Number Toolkit
# Prime Number Toolkit

# Check single number
# num = int(input("Enter a number to check prime: "))

# if num <= 1:
#     print("Not Prime")
# else:
#     for i in range(2, num):
#         if num % i == 0:
#             print("Not Prime")
#             break
#     else:
#         print("Prime")

# # Print primes in a range
# start = int(input("Enter start range: "))
# end = int(input("Enter end range: "))

# print("Prime numbers in range:")
# for n in range(start, end + 1):
#     if n > 1:
#         for i in range(2, n):
#             if n % i == 0:
#                 break
#         else:
#             print(n)


#Mini Project : 19 - Menu-Driven Utility App
# print("1.Calculator 2.String Ops 3.Number Ops")
# choice = int(input("Choose: "))

# if choice == 1:
#     a = int(input("A: "))
#     b = int(input("B: "))
#     print("Sum:", a + b)

# elif choice == 2:
#     s = input("String: ")
#     print("Upper:", s.upper())

# elif choice == 3:
#     n = int(input("Number: "))
#     print("Even" if n % 2 == 0 else "Odd")

#Mini project :20 Mini Library System
# books = []

# while True:
#     print("1.Add 2.Remove 3.Display 4.Exit")
#     ch = int(input("Choice: "))

#     if ch == 1:
#         books.append(input("Book name: "))
#     elif ch == 2:
#         books.remove(input("Book name: "))
#     elif ch == 3:
#         print(books)
#     else:
#         break

#Mini Project :21 Contact Management System
# contacts = {}

# while True:
#     print("1.Add 2.Search 3.Delete 4.Exit")
#     ch = int(input("Choice: "))

#     if ch == 1:
#         name = input("Name: ")
#         phone = input("Phone: ")
#         contacts[name] = phone
#     elif ch == 2:
#         name = input("Name: ")
#         print(contacts.get(name, "Not found"))
#     elif ch == 3:
#         contacts.pop(input("Name: "), None)
#     else:
#         break

#Mini project :22 - Expense Tracker
# expenses = []

# n = int(input("Number of expenses: "))
# for i in range(n):
#     expenses.append(float(input("Amount: ")))

# print("Total:", sum(expenses))
# print("Average:", sum(expenses)/len(expenses))

##Mini Project : 23 Shopping Cart System
# cart = []

# n = int(input("Number of items: "))
# for i in range(n):
#     cart.append(int(input("Item price: ")))

# print("Total Bill:", sum(cart))

#Mini Project : 24 Number Pattern Generator
# n = int(input("Enter rows: "))

# for i in range(1, n+1):
#     for j in range(i):
#         print("*", end=" ")
#     print()

# for i in range(1, n+1):
#     for j in range(1, i+1):
#         print(j, end=" ")
#     print()


#Mini Project : 25 Mini Text-Based Game
print("You are at a crossroads.")
choice = input("Left or Right? ").lower()

if choice == "left":
    print("You found a treasure!")
elif choice == "right":
    print("You met a monster!")
else:
    print("Game Over")



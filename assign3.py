# 13 library charges calculation
# days = int(input("Enter number of days: "))

# if days <= 5:
#     charge = days * 2
# elif days <= 10:
#     charge = days * 3
# elif days <= 15:
#     charge = days * 4
# else:
#     charge = days * 5

# print("Library charge: Rs.", charge)

# 14 arrange three numbers in descending order

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))

# numbers = [a, b, c]
# numbers.sort(reverse=True)

# print("Descending order:", numbers)

# 15 find the greatest number (three numbers)

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))

# print("Greatest number is:", max(a, b, c))


# 16 attendance percentage & eligibility

# attendance = float(input("Enter attendance percentage: "))

# if attendance >= 75:
#     print("Eligible to sit in exam")
# else:
#     print("Not eligible to sit in exam")

# 17 find middle number (three inputs)

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))

# numbers = [a, b, c]
# numbers.sort()

# print("Middle number is:", numbers[1])

# 18 class attendance percentage 

# total_classes = int(input("Enter total classes: "))
# attended_classes = int(input("Enter attended classes: "))

# percentage = (attended_classes / total_classes) * 100
# print("Attendance Percentage:", percentage)

# if percentage >= 75:
#     print("Eligible to sit in the exam")
# else:
#     print("Not eligible to sit in the exam")

    
# 19 library charges calculation

# days = int(input("Enter number of days: "))

# if days <= 5:
#     charge = days * 2
# elif days <= 10:
#     charge = days * 3
# elif days <= 15:
#     charge = days * 4
# else:
#     charge = days * 5

# print("Total library charge: Rs.", charge)


# 20 upsc selection process

# age = int(input("Enter age: "))
# graduate = input("Are you a graduate (yes/no): ")
# nationality = input("Nationality: ")

# if age >= 21 and age <= 32 and graduate == "yes" and nationality == "Indian":
#     print("Eligible for Prelims")
    
#     prelims = int(input("Enter Prelims score: "))
#     if prelims >= 100:
#         print("Passed Prelims")
        
#         mains = int(input("Enter Mains score: "))
#         if mains >= 750:
#             print("Passed Mains")
            
#             interview = int(input("Enter Interview score: "))
#             if interview >= 150:
#                 print("Congratulations! You cleared UPSC.")
#             else:
#                 print("You failed the Interview.")
#         else:
#             print("You failed Mains.")
#     else:
#         print("You failed Prelims.")
# else:
#     print("Not eligible for UPSC.")

# 21 menu driven login system 

# phone = "1234567890"
# otp = "1234"
# email = "user@example.com"
# password = "password123"

# print("1. Login with Phone")
# print("2. Login with Email")
# print("3. Exit")

# choice = input("Enter choice: ")

# if choice == "1":
#     p = input("Enter phone number: ")
#     o = input("Enter OTP: ")

#     if p == phone and o == otp:
#         print("Login successful with phone!")
#     else:
#         print("Invalid phone or OTP")

# elif choice == "2":
#     e = input("Enter email: ")
#     pw = input("Enter password: ")

#     if e == email and pw == password:
#         print("Login successful with email!")
#     else:
#         print("Invalid email or password")

# elif choice == "3":
#     print("Exiting the program. Have a nice day!")

# else:
#     print("Invalid choice")

    
#22 KBC Game (simple Version)

# score = 0
# correct = 0
# wrong = 0
# skipped = 0

# print("Q1: Capital of India?")
# print("A. Mumbai  B. Delhi  C. Chennai  D. Kolkata")
# ans = input("Answer or skip: ")

# if ans == "B":
#     score += 1000
#     correct += 1
# elif ans == "skip":
#     skipped += 1
# else:
#     wrong += 1

# print("Game Over")
# print("Total Score:", score)
# print("Correct:", correct)
# print("Wrong:", wrong)
# print("Skipped:", skipped)


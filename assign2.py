# 1. TASK CALCULATE THE PROFIT PERCENTAGE
# COST=float(input("ENTER COST PRICE:"))
# SELL=float(input("ENTER SELLING PRICE:"))
# if SELL>COST:
#     PROFIT = SELL-COST
#     PERCENT= (PROFIT/COST)*100
#     print("PROFIT:",PERCENT, "%")
# elif COST>SELL:
#     LOSS=COST-SELL
#     PERCENT=(LOSS/COST)*100
#     print("LOSS:",PERCENT, "%")
# else:
#     print("NO PROFIT NO LOSS")

#  2. CRICKET STATS ANALYZER



# 3 retirement age calculator

# age=int(input("enter your age:"))

# if age < 65:
#     print("years left for retierment:", 65-age)
# else:
#     print("you have already reach retirement age")

# 4 calculate area of a circle

# radius= float(input("enter radius:"))
# area= 4.13*radius*radius 
# print("area of circle =", area)

# 5 salary calculation

# base_salary=50000
# bonus=5000
# tax_rate=0.10
# other_charges=2000

# gross_salary = base_salary+ bonus
# tax = gross_salary * tax_rate
# net_salary = gross_salary - tax 
# -other_charges
# print("gross salary=",gross_salary)
# print("tax=",tax)
# print("net salary=",net_salary)

# 6 bank loan approval system

# age = int(input("Enter age: "))
# income = int(input("Enter monthly income: "))
# credit_score = int(input("Enter credit score: "))
# debt = int(input("Enter outstanding debt: "))

# if age >= 18 and age <= 60 and income >= 25000 and credit_score >= 700 and debt <= 10000:
#     print("Loan Approved")
# else:
#     print("Loan Rejected")

# 7 student interview eligibility checker

# academic_score= float(input("enter academic score (%):"))
# attendance = float(input("enter attendance percentage(%):"))
# extra_activity=input("participated in extracurricular activities(yes/no):").lower()

# if  academic_score >=60 and attendance >= 75 and extra_activity == "yes":
 
#     print("eligibility for interview")
# else: 
#     print("not eligibile for interview")

# 8 validation email domain (python)

# email=input("enter your email address:")
# if  email.endswith ("@gmail.com"):
#     print("email is eligible for registration")
# else:
#     print("email is not eligible for registration")

# 9 employee access level system (system object check)

# admin="admin"
# staff="staff"
# visitor="visitor"
# emp1_access = admin
# emp2_access = admin
# if  emp1_access is emp2_access:
#     print("both employees have the same access level object.")
# else:
#     print("employees have different access level objects.")

# 10 student grading system

# marks=int(input("enter marks:"))
# if  marks < 0 or marks > 100:
#     print("invalid marks")
# elif marks>=90:
#     print("grade A")
# elif  marks>=80:
#     print("grade B")
# elif marks>=70:
#     print("grade C")
# elif marks>=60:
#     print("grade D")
# elif marks>=50:
#     print("grade E")
# else:
#     print("grade F")

# 11 Authentication system 
# username = "user1"
# password = "pass@123"

# u = input("Enter username: ")
# p = input("Enter password: ")

# if u == username and p == password:
#     print("Authentication successful.")
# else:
#     print("Authentication failed.")

# 12 employee salary based years of experience

# years = int(input("Enter years of experience: "))

# if years >= 10:
#     salary = 80000
#     print("Senior Employee")
#     if years > 15:
#         salary += 5000
#         print("Bonus added")
# elif years >= 5:
#     salary = 50000
#     print("Mid-Level Employee")
# else:
#     salary = 30000
#     print("Junior Employee")

# print("Salary:", salary)


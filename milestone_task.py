# TASK 1: Using Python or PHP or Java or Ruby or JavaScript
# Write a program that prompts the user to enter the base and height of a triangle and returns its area.
base = float(input("Enter the base of the triangle: "))
height = float(input("Enter the height of the triangle: "))
area = 0.5 * base * height
print(f"The area of the triangle is: {area}")

# TASK 2: Using Python or PHP or Java or Ruby or JavaScript
# Prompt the user for a number either on a form input or the terminal. Depending on whether the number is even or odd, display  either “odd” or “even” to the user.
#  Hint: how does an even / odd number react differently when divided by 2?
# Extras:
# If the number is a multiple of 4, print out “divisible by 4”.
number = input("Enter a number: ")
num = int(number)
if num % 4 == 0:
    print("divisible by 4")
elif num % 2 == 0:
    print("even")
else:
    print("odd")

#     TASK 3: Using Python or PHP or Java or Ruby or JavaScript
# Write a program which gets a phone number from a form input or terminal. Validates the phone number by
#  checking if it starts with +254.. or 07.. or 7… or 254.. or 01... or  1.. 
# Convert the number to start with +254… 
# e.g if a user enters “0712345678”, the program should display “+254712345678”
# e.g if a user enters “0112345678”, the program should display “+254112345678”
# e.g if a user enters “712345678”, the program should display “+254712345678
# phone_number=input("Enter phone number:")


# TASK 4: Using Python or PHP or Java or Ruby or JavaScript
# Write a program which accepts email as form input or from terminal.
#  Validate the email by checking if it's a valid email. 
# Hint: Check if it contains an “@” symbol and “.” symbol.
email=input("Enter your email:")
if "@" in email and "." in email:
    print(f"'{email}' Valid email.")
else:
    print("Invalid email! It must contain both '@'and '.'symbols.")

# TASK 5: Using Python or PHP or Java or Ruby or JavaScript
# Implement a program that takes 3 users  inputs from the terminal or the Browser, and 
# stores them in three variables. Return the largest of the three. Do
# this without using the the inbuilt max () function!
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))
if num1 >= num2 and num1 >= num3:
   largest=num1 
elif num2 >= num1 and num2 >= num3:
    largest=num2 
else:
    largest=num3

    print(f"The largest number is: {largest}")   

    
# TASK 6:Using Python or PHP or Java or Ruby or JavaScript
# Write a program that lets the user input a password. Give them only 4 
# attempts to check the passwords entered against “admin@123”. If the password is 
# correct access is granted. After you show them a message , the account is blocked.
correct_password = "admin@123"
attempts = 0
max_attempts = 4
while attempts < max_attempts:
     password = input("Enter password: ")
     attempts += 1

     if password == correct_password:
        print("Access granted!")
        break
else:
   remaining =max_attempts - attempts
if remaining > 0:
   print(f"Incorrect password: attempts left: {remaining}")
else:
   print("Acount Blocked")

#TASK 7: Using Python or PHP or Java or Ruby or JavaScript
# Write that prompts the user to input student marks. The input should be 
# between 0 and 100.Then output the correct grade: 
# A > 79 , B - 60 to 79, C  > 49 to 59, D - 40 to 49, E - less 40
marks = float(input("Enter student marks:"))
if marks < 0 or marks > 100:
     print("Invalid input. Please enter a value between 0 and 100.")
else:
      if marks > 79:
         grade = 'A'
      elif marks >= 60:
         grade = 'B'
      elif marks >= 49:
        grade = 'C'
      elif marks >= 40:
       grade = 'D'
      else:
          grade = 'E'
            
      print(f"The grade is: {grade}")

#       TASK 8: Using Python or PHP or Java or Ruby or JavaScript
# Write a program that takes as input the speed of a car e.g 80. If the speed is less than 70, it should print “Ok”. Otherwise,
#  for every 5 km/s above the speed limit (70), it should give the driver one demerit point and print the total number of demerit points.
# For example, if the speed is 80, it should print: “Points: 2”. If the driver gets more than 12 points, the function should print: “License suspended”
speed =int(input("Enter the speed:"))
speed_limit = 70
km_per_point = 5
if speed <= speed_limit:
        print("Ok")
else:
        points = (speed - speed_limit) // km_per_point
        if points > 12:
            print("License suspended")
        else:
            print(f"Points: {points}")

#             TASK 9: Using Python or PHP or Java or Ruby or JavaScript
# Write a program called stars. It should prompt the user for a number, and it should print the number of stars till the number entered.
# Example If rows is 5, it should print the following:
# *
# **
# ***
# ****
# *****.....
stars = int(input("Enter a number of stars: "))
for i in range(1, stars + 1):
    print("*" * i)


# TASK 10: Using Python or PHP or Java or Ruby or JavaScript
# Write a program that calculates the total stock in a company from the array/list below if 
# we know that the stock is the last digit in every array/list.
# prods = [['omo','30kshs','300'], ['milk','50kshs','200'],['bread','45kshs','359'], ['coffee','5kshs','79']]
prods = [['omo','30kshs','300'], ['milk','50kshs','200'],
         ['bread','45kshs','359'], ['coffee','5kshs','79']]

total_stock = 0
for item in prods:
    total_stock += int(item[-1])

print(f"Total Stock: {total_stock}")

# TASK 11: Using Python or PHP or Java or Ruby or JavaScript
# Write a program that takes the date of birth of a person and the 
# program outputs the age in terms of years,months,days TODAY.datetime
# y = int(input("Enter birth year (YYYY): "))
# m = int(input("Enter birth month (1-12): "))
# d = int(input("Enter birth day (1-31): "))
# calculate_exact_age = date.today()
    
# age_y, age_m, age_d = calculate_exact_age(y, m, d)
# print(f"\nYour exact age today is: {age_y} years, {age_m} months, and {age_d} days.")

# TASK 12: Using Python or PHP or Java or Ruby or JavaScript
# Write a program that prints the largest of 4 inputs taken as input from a user.
num1 =float(input("Enter the first number:"))
num2 =float(input("Enter the second number:"))
num3 =float(input("Enter the third number:"))
num4 =float(input("Enter the fourth number:"))
largest = max(num1, num2, num3, num4)
print(f"The largest number is: {largest}")

# TASK 13: Using Python or PHP or Java or Ruby or JavaScript or C# or Go
# Write a program that takes the email and password as input from a user and
# checks if they are equal to “admin@mail.com” and password is “Admin@123” , if so then print  “Login is Successful” and if not print “Invalid username or password”. ONLY accept 
# 3 tries after which it notifies you that you have been blocked.
# email = input("Enter your email:")
# password = input("Enter your password:")
correct_email = "admin@mail.com"
correct_password = "Admin@123"
attempts = 0
max_attempts = 3
while attempts < max_attempts:
    email = input("Enter email: ")
    password = input("Enter password: ")

    if email == correct_email and password == correct_password:
        print("Login is Successful")
        break
    else:
        attempts += 1
        print("Invalid username or password")
        
        if attempts == max_attempts:
            print("You have been blocked")

# TASK 14: Using Python or PHP or Java or Ruby or JavaScript
# Write a program that takes input of 2 values and adds them. 
# The program should only accept numbers and floats only or otherwise 
# display an error “invalid character entered” and take the user to re-enter the inputs 
# num1 = float(input("Enter the first number: "))
# num2 = float(input("Enter the second number: "))
# result = num1 + num2
# print(f"The sum is: {result}")
while True:
        try:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
            result = num1 + num2
            print(f"The sum is: {result}")
            break 
            
        except ValueError:
            print("invalid character entered")

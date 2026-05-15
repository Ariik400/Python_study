# # Take three inputs from a user, separately. Print the largest of the numbers.
# #     Hint: Determine what type of data is taken in as input.
# # 2.Take as input from a user the temperature if the temperature is above 30°C display “The temperature
# #  is too high”,if the temperature
# #  is above 15 display “Normal temperature” otherwise display “Cold temperature”
# # 3.	Write a Python program that checks if a variable x is between 10 and 20 (inclusive)
# # and if another variable y is greater than 100. If both conditions are true, print
# #  "Conditions met", otherwise print "Conditions not met"
# # 4. Write a Python program that checks if a variable password is 
# # equal to the string "secret123". If it is, print "Access   granted", otherwise print "Access denied"

# # num1=input('enter the first number:')
# # num1=int(num1)
# # num2=input('enter the second number:')
# # num2=int(num2)
# # num3=input('enter the third number:')
# # num3=int(num3)
# # num4=input("enter the fourth number")

# # if num1>num2 and num1>num3:
# #     print(num1)

# # elif num2>num1 and num2>num3:
# #     print(num2)
# # else:
# #     print(num3)

# temp=input('enter the temperature')
# temp=float(temp)
# if temp>30:
#     print('The temprature is too high')
# elif temp>15 and temp<=30:
#     print('Normal temperature')
# else:
#     print('Cold temperature')


number=input("enter the number:")

if number < 10:
  print('small')
elif number > 10 and number < 50:
    print('medium')
else:
    print('large')

email=input('Enter the email:')

password=input('Enter password:')
correct_email="admin@gmail.com"
correct_password="admin123"
if email==correct_email and password==correct_password:
 print('Access granted')
else:
 print('Access Denied')
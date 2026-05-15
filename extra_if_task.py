# write a program that checks login credentials
# Access granted if email=admin@gmail.com and password=admin@123
# # wrong password if email is correct but password is wrong email not found otherwise

email=input('Enter your email:')
password=input('Enter your password:')
correct_email="admin@gmail.com"
correct_password="Admin@123"
if email==correct_email and password==correct_password:
 print("Access granted")
elif email==correct_email and password!=correct_password:
 print("wrong password")
else:
 print("Email not found")

# #  create a program that validates an email
# "Invalid email" if it does not contain "@"or "." 
# :
# "Gmail account" if it ends with "@gmail.com"
#  "other email provider" otherwise
email=input("enter your email:")
if "@" not in email or "." not in email:
 print("Invalid email")
elif email.endswith("@gmail.com"):
 print("Gmail account")
else:
 print("otherwise email provider")

#  write a program that checks password strength:
#  "weak"if length<6
#  "moderate" if length 6-10 and contains at least one digit
# "strong" if length>10 and contains both digits and uppercase
password=input("enter password:")

if len("password")<6:
 print("weak")
elif len("password") >=6 and len(password)<=10 and password.isalnum():
 print("moderate")
else:
 print("strong")

# write program that checks password:
# "Invalid" if it does not start of capital letter
# "Invalid" if it does end with a number
# "valid password" otherwise

password=input("enter your password")
if not password[0].isupper() and password:
 print("Invalid")
else:
 print("Valid password")

 number=int(number)
 if number%3==0:
  print('Fizz')
 elif number%5==0:
  print('Buzz')
 else:
  print(number)


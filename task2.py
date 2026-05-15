# Convert a float to an integer with an inbuilt function in Python
# temp = 56.8926 to 57
number1=56.8926
numbe1=float(number1)
number1=round(number1)
print(number1)

# Convert the float below to give the results as follows
# temp = 56.8926 to 56.89 
temp=56.8926
temp=float(temp)
temp=round(temp,2)
print(temp)

# Convert the float below to give the results as follows
# temp = 56.8926 to 56.893 
temp2=56.8926
temp2=float(temp2)
temp2=round(temp2,3)
print(temp2)
# Convert the float below to give the results as follows
# temp=56.8926 to 8.926 
tem3=56.8926
tem3=(str(tem3)[3:])
tem3=tem3[0]+'.'+tem3[1:]
tem3=float(tem3)
print(tem3)



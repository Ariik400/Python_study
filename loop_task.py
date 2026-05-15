# Write a program that displays a numbers 1 to 50 inside a list.
numbers = list(range(1, 51))
print("Full List (1-50):", numbers)
# From 1 above display the ones divisible by 7 or 5 inside a list.
divisible_list = [num for num in numbers if num % 7 == 0 or num % 5 == 0]

print("\nNumbers divisible by 7 or 5:", divisible_list)

# Find sum and average of values in the range between 10 to 40.
values = []
ran = list(range(10,41))
print(ran)
total = 0
count =0
for i in ran:
    total=total+1
    count=count+1
print(total)
print(count)
average=total/count
print(average)

# Put in a list the first 10 odd numbers between 10 to 50.
odd_list = list(range(11, 51, 2))[:10]
print(f"First 10 odd numbers: {odd_list}")
 
# write a program that takes a number as input and prints its multiplication table up to 10 using a for loop.
num = int(input("Enter a number: "))
print(f"Multiplication Table for {num}:")
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

# write a program that counts and prints the number of even numbers between 1 and 50 using a for loop
# ls1 = [ (“Jay”, ‘20’), (“Mo”, ‘30’), (“Mya”, ‘32’) ]
# Display the total quantity of the 3 above.
lst1=[("Jay", "20"), ("Mo", "30"),("May","32")]
total_quantity=0
for i in lst1:
    quantity=int(i[1])
    total_quantity=total_quantity+quantity
    print(total_quantity)

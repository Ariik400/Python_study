fruits=["mango", "apple", "banana"]
for i in fruits:
    print(i)

    # display even numbers betwween 10 and 100
numbers=list(range(10,101))
even_numbers=[]
for i in numbers:
 if i%2==0:
   even_numbers.append(i)
print(even_numbers)

numbers=list(range(1,101))
nums=[]
for i in numbers: 
    if i%3==0 and i% 7 ==0:
       nums.append(i)
print(nums)


# . numbers = (10, 20, 30, 40, 50)Add 60 to the end,Replace 30 with 35.
# . values = (15, 5, 30, 25, 10) arrange the elements in ascending order.
# . fruits = ("apple", "banana", "cherry", "banana", "mango", "banana")
# Count occurrences of "banana",Remove all occurrences of "banana".
# . names = ("Alice", "Bob", "Charlie", "David") Reverse the order of elements using sort method.
# . colors = ("red", "blue", "green")add "yellow" at index 1,Extend with ["purple", "orange"]

# add and replace
numbers=(10,20,30,40,50)
numbers=list(numbers)
numbers.append(60)
numbers=tuple(numbers)
print(numbers)
numbers=list(numbers)
numbers[2]=[35]
numbers=tuple(numbers)
print(numbers)

# sort in asc order
values=(15,5,30,25,10)
values=list(values)
values.sort()
values=tuple(values)
print(values)

# count occurences of banana
fruits=("apple","banana","cherry","banana","mango","banana")
banana_count=fruits.count("banana")
print(banana_count)

# remove occurences of banana
fruits=("apple","banana","cherry","banana","mango","banana")
fruits=list(fruits)
fruits.remove("banana")
fruits=tuple(item for item in fruits if item !="banana")
print(fruits)
# sort by reverse
names=("Alice", "Bob", "Charlie", "David")
names=list(names)
names.sort(reverse=True)
names=tuple(names)
print(names)

# insert yellow
colors=("red", "blue", "green")
color2=["purple","orange"]
colors=list(colors)
colors.insert(1,"yellow")
colors=tuple(colors)
print(colors)

# extend
colors=("red","blue","green")
color2=["purple","orange"]
colors=list(colors)
color2=list(color2)
colors.extend(color2)
colors=tuple(colors)
print(colors)

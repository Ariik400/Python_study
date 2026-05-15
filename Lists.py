# create a list of fruits
fruits=['Mango','Banana','Orange','Lemon']
print(type(fruits))
print(fruits)
print(fruits[1])
# update item
fruits[1]='apple'
print(fruits)

# slice
print(fruits[2:3])
print(fruits[1:4:2]) 

numbers=[1,2,3,4,5,6,7,8,9,10]
print(numbers[::-1])

numbers=[1,2,3,4,5,['alex','mary',['a','b']],6,7,8,9,10]

print(numbers[5][1])
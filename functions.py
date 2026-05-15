def hello():
    print('Hello Aex')

hello()

# calculate the area of triangle
def triangle_area():
    base=10
    height=20
    area=0.5*base*height
    print(area)

triangle_area()

# calculate the area of a circle
def area_circle(r):
    pi=3.14
    area=pi*r**2
    print(area)

area_circle(14)
area_circle(20)

# create a function that calculate the area of a rectangle
def area_rectangle(l,w):
    area=l*w
    print(area)

area_rectangle(5,6)
area_rectangle(8,9)

# create a function that checks if the number is even
def even_number():
    number = input("Enter a number: ")
    num = int(number)
if number % 2 == 0:
   print("this is an even number")
else:
    print("this is an odd number")
   
even_number()


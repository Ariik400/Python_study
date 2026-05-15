days_of_the_week=('Sun','Mon','Tue','Wed','Thur','Fri','Sat')

print(type(days_of_the_week))
print(days_of_the_week[1])
print(days_of_the_week[2:4])
print(days_of_the_week[6])

print(days_of_the_week[4:7])

# convert days of the week
days_of_the_week=list(days_of_the_week)
print(type(days_of_the_week))
# modify
days_of_the_week[2]='Tuesday'
# convert back to a tuple
days_of_the_week=tuple(days_of_the_week)
print(days_of_the_week)
# sun to sunday
days_of_the_week=list(days_of_the_week)
days_of_the_week[0]='Sunday'
days_of_the_week=tuple(days_of_the_week)
print(days_of_the_week)
# add Jan
days_of_the_week=list(days_of_the_week)
days_of_the_week.append('Jan')
days_of_the_week=tuple(days_of_the_week)
print(days_of_the_week) 
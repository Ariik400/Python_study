# # A school wants to stop students with pending balances from sitting exams.
# # create s program that checks a student's fee balance is greater than zero, deny access to the exams card
# # otherwise allow printing.

balance = float(input("Enter student fee balance:"))
if balance > 0:
    print("Access Denied : you have fee balance of ksh" ,balance,)
else:
    print("Access Granted")
    print("You may print exam card")

# # A parking company wants to automate entry control.Build a program  that stores the total parking
# # spaces and occupied spaces, then calculates available slots. If the slots is full, deny new entry.
total_spaces =int(input("Enter total spaces:"))
occupied_spaces = int(input("Enter occupied spaces:"))
available_space =  total_spaces - occupied_spaces
if available_space > 0:
    available_space-=1
    print("Entry allow:spaces occupied",occupied_spaces,"availabe slots",available_space)
else:
    print("Entery denied.Parking lot is full")
# 
#    A mobile network provider wants to warn customers when internet bundles are low.
#     Bulid a program that checks  remaining data in MB.If below 100MB,warn the user.If zero,block.
bundles = input("Enter bundles MB:")
bundles = int(bundles)
if bundles == 0:
    print("Browsing Blocked: You have 0MB remaining. Please top up")
elif bundles < 100:
    print(" Warning:Low Bundles you only have" ,bundles, " MB left.")
else:
    print(" you have" ,bundles,"MB remaining.")

# A retail shop wants to identify wholesale  customers. Create a system that checks how many items
# a customer has bought. if items are more than five, reward points should be given
items_bought = int(input("Enter number of items:"))
wholesale_threshold = 5
reward_points = items_bought/wholesale_threshold
if items_bought > wholesale_threshold:
    print(f"you have bought {items_bought} items.")
    print(f"you have earned {reward_points} rewards point")

else:
    print( f"you have bought {items_bought} items. Buy more than 5 to earn points.")

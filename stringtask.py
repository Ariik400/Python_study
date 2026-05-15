# Create a new python file stringtask.py and attempt the 5 questions below:
# Clean up the following variable to give the clean version in lower case. Using inbuilt methods in the str class 
# name = “  JOHn  .“ to “john”
# Slice the below string to get you the resulting sentence:
# sentence_one = “The Dog Breed is German Shepherd” only display “Breed is German”
# sentence_two = “Defeats for the Clinton forces, this was her moment of triumph” only display “Clinton forces”
# Split the below sentence using a semicolon i.e ; And display length of the result. 
# “The lazy dog; ran so fast; it hit the wall.” 
# first_name="  Joh.n"  last_name="   Do,e" Clean up and display Full name i.e John Doe
# Having the string r = '["E","W","C"]' #Manipulate it to display EWC
# Attempt questions in the link below. Whether you get the right answer or not, still read the solution explanation.

name ="  JOHn  ."  
name=name.replace(".", "")
name=name.strip()
name=name.lower()
print(name)

# slice
sentence_one="The dog Breed is German shepherd"
print(sentence_one [8:23])
sentence_two="Defeats for the Clinton forces,this was her moment of triumph" "Clinto Forces"
print(sentence_two[16:30])

# split
sentence3="The lazy dog; ran so fast; it hit the wall."
split=sentence3.split(",")
print(split)

first_name="  Joh.n"
last_name="Do,e"

first_name=first_name.strip()
first_name=first_name.replace(",",",")
print(first_name)
last_name=last_name.strip()
last_name=last_name.replace(".",",")
print(last_name)
full_name=first_name+" "+last_name
print(full_name)
# replace
r='["E", "W","C"]'
r=r.replace(",","")
r=r.replace('"',"")
r=r.replace("[","")
r=r.replace("[]","")
print(r)
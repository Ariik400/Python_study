text="Software development"
# capitalized used to make the first letter uppercase
text1=text.capitalize()

print(text1)
# upper ->
text2=text.upper()
print(text2)

# casefold
text3=text.casefold()
print(text3)
# lower
text4=text.lower()

# count -> counts the number of appearance of specific character in string

print(text.count('e'))

# .strip() removing landing and trailing spaces
text_strip= "    software Development    "
print(len(text_strip))

text_strip=text.strip()
print(len(text_strip))

# .find() returns the index of the first occurence of a character 
#  returns -1 if the character is not available

text="software Developer"
print(text.find('d'))

# .index() returns the index of the first occurence of a character returns error
# replace
text=text.replace('software','python')
print(text)

# split used to split a string using a specific character
email="dutarik@gmail.com"
split_email=email.split('@')
print(split_email)
text="software Development"
text=text.split()
print(text)

# quiz1
text="   jUnIoR develOper   "
text=text.strip()
text=text.capitalize()
print(text)

# clean to junior developer
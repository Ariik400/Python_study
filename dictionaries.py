my_dict={
    "name":"Ariik Dut",
    "Gender":"Male",
    "age":26,
    "city":"Nairobi",
    "location":"thonpiny"
    
}
print(my_dict)
print(type(my_dict))

# accessing values in a dictionary we use keys

print(my_dict["age"])
print(my_dict["city"])

# update
my_dict["age"]=40
print(my_dict)

# adding a new property
my_dict["occupation"]="Software Developer"
print(my_dict)

my_dict["county"]="Akok"
print(my_dict)

# dictionary method
my_dict.pop('age')
print(my_dict)

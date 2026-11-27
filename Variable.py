first_name="Shubham" 
#this is variable we can directly store value
last_name="kishor"

print(f"this is {first_name} and the last name is {last_name}") 
#this is technique to print directly

print("-------------------------------------------")

#for removing unnecessary spaces in string 

name="Shubham    "
last="   kishor"

print(f"first {name} last{last}") #it will contain spaces
name=name.rstrip()
last=last.lstrip()
print(f"first {name} last {last}")

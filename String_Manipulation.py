list=["ram","raju","ganesh"]
print(list)
print("---------Apend Function----------")

#1.Adding by using append function
list.append("Karan")
print(list)

print("-----------Clear function------------")
#2.clear all element by using clear function

list.clear();
print(list)


print("-----------deleting using del-----------")
#3.Deleting element by using del
list=["ram","raju","ganesh"]
del list[0] #here we must pass index
print(list)

print("------------remove function--------------")
#3.Deleting element by using remove function 
#Note: it delete only multiple occuence element

list.append("karan")

list.remove("karan")
print(list)

print("-------------insert Function-------------------")
#4.Adding element by using insert function in specific location

list.insert(0,'AKHIL')
print(list)

print("------------------Count function-------------------")

list.append("ganesh")
print(list)

value=list.count('ganesh')
print(value)

print("------------------Copy function-------------------")
#copy(): Returns a shallow copy of the list.

list2=['alex','bitu']


copyList=list.copy()
print(copyList)

print("------------------extend function-------------------")

print("------------------indexof function-------------------")

print("------------------POP function-------------------")














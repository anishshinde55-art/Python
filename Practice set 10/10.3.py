class comp:
    a=4

b=comp()
print(b.a) #prints class attribute because instance attribute is not present 
b.a=0 #Instance attribute is set 
print(b.a)#Prints the instance attribute because instance attribute is present
print(comp.a) #Prints the class attribute 
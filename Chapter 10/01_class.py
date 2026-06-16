class Employee :  # class employee hai
    language="Python"  # langauge and salary are class attributes
    salary=1200000

Anish =Employee()     #Anish is object
Anish.name="Anish Shinde" # This is an object (instance) attribute
print(Anish.name,Anish.language,Anish.salary)

om = Employee() # om is object 
om.name="Om Shelke"
print(om.name,om.salary,om.language)


#Here name is object attribute and salary and language are class attributes
#as they directly belong to the class
class Employee:
    Company = "ITC"
    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary}")


#class Programmer:
   # Company = "ITC InfoTech"
    #def show(self):
     #   print(f"The name is {self.name} and the salary is {self.salary}")


    #def Showlanguage(self):
     #   print(f"The name is {self.name} and he is good with {self.language} language")  

class Programmer(Employee):
    Company ="ITC InfoTech"
    def Showlanguage(self):
      print(f"The name is {self.name} and he is good with {self.language} language")  

a=Employee()
b=Programmer()

print(a.Company , b.Company)


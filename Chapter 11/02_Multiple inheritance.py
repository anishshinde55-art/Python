class Employee:
    Company = "ITC"
    name="Default name"
    def show(self):
        print(f"The name is {self.name} and the salary is {self.Company}")

class coder:
    language="Python"
    def printLanguage(self):
        print(f"Out of all the languages here is your language:{self.language}")
#class Programmer:
   # Company = "ITC InfoTech"
    #def show(self):
     #   print(f"The name is {self.name} and the salary is {self.salary}")


    #def Showlanguage(self):
     #   print(f"The name is {self.name} and he is good with {self.language} language")  

class Programmer(Employee,coder):
    Company ="ITC InfoTech"
    def Showlanguage(self):
      print(f"The name is {self.Company} and he is good with {self.language} language")  

a=Employee()
b=Programmer()

b.show()
b.printLanguage()
b.Showlanguage()
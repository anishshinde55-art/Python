class programmer:
    company="Microsoft"
    def __init__(self,name,salary,pincode):
        self.name=name
        self.salary=salary
        self.pincode=pincode


p= programmer("Anish",12000000,411046)
print(p.name,p.salary,p.pincode,p.company)        

s= programmer("Rancho",1234567,21334)
print(s.name,s.salary,s.pincode,s.company)
from random import randint
class Train:
    def __init__(slf,trainNo):
        slf.trainNo = trainNo

    def book(self,fro,to):
        print(f"Ticket is booked in train no:{self.trainNo} from{fro}to{to}")

        

    def getstatus(harry):
        print(f"Ticket  no:{harry.trainNo} is running on time")

    def getfare(self,fro,to):
        print(f"Ticket  fare in train no:{self.trainNo} from{fro}to{to} is {randint(222,5555)}")


t=Train(124444)
t.book("Rampur","Delhi")
t.getstatus()
t.getfare("Rampur","Delhi")
#hoga kuch nahi self ko dusre word se change karne se par acchi habit nahi hai
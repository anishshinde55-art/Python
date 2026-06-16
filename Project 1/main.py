import random # module ko import kiya
'''
1 for snake 
-1 for water
0 for gun
'''
computer=random.choice([-1, 0, 1])
youstr=input("Enter your choice:")
youDict={"S":1,"W":-1,"G":0}
reversedDict={1:"Snake",-1:"Water",0:"Gun"}
you=youDict[youstr]
# iss dictinary mein wo youstr dal do jo user ne enter kiya hai uske baad jo value aaye wo you  mein assign kar do
# by now we have 2 numbers(variables),you and computer
print(f"You chose{reversedDict[you]}\nComputer chose {reversedDict[computer]}")
if(computer==you):
    print("its draw")
else:    
 if(computer==-1 and you ==1):
    print("You win")
 elif(computer==-1 and you==0):
    print("you lose")
 elif(computer==1 and you==-1):
    print("You lose")
 elif(computer==1 and you==0):
    print("You win")    
 elif(computer==0 and you==-1):
    print("You win")
 elif(computer==0 and you==1):
    print("You lose") 
 else:
    print("Something went wrong")



#if((computer-you)==-1 or (computer-you)==2):
  # print("You lose")
#else:
#   print("You win")      
#Rule Reminder:

#Snake drinks Water 🐍 > 💧

#Water drowns Gun 💧 > 🔫

#Gun kills Snake 🔫 > 🐍

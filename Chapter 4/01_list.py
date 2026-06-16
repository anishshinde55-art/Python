friends=["Apple","Orange",5,345.06,False,"Aakash","Rohan"]
print(friends[0])
#ek string se dusri nayi string bana sakte ho lekin existing string mein changes nahi kar sakte par list mein change kar sakte ho
friends[0]="Grapes"#unlike strings list are mutable
print(friends)
print(friends[1:4])
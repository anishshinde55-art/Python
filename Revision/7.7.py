''' for n=3
  *
 *** 
*****
'''
n=int(input("Enter you number:"))
for i in range(1,n+1):
    print(" "*(n-i),end="")  # spaces 
    print("*"*(2*i-1),end="") # stars
    print("")


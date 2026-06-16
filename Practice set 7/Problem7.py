''' for n=3
  *
 *** 
*****
'''
n=int(input("Enter the number:"))
for i in range (1,n+1):
   print(" "*(n-i),end="") #end = " print statement bydefault ek new line add nahi karta"
   print("*"* (2*i-1),end="")
   print("")
       

  # (n-i) times humein spaces print karni hai yaha n is the number of rows    i is  kutla row var(row number) aahes row loop variable aahe change hot rahato
  #2*i-1 ye odd number ki series hoti hai for i=1
  #2i+1 ye odd number ki series hoti hai for i=0

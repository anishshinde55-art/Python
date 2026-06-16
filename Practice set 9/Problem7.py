line=1
with open("log.txt") as f:
     lines=f.readlines() # tu log ki jaga content bhi likh sakta hai matlab file ka name ya content dono chalta hai

lineno=1
for line in lines :
 if ("python"in line):
     print(f"Yes python is present. line no:{lineno}")
     break #break karege toh else nahi chalega
 lineno +=1   
else:
     print("No python is not present")   

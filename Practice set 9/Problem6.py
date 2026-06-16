with open("log.txt") as f:
     log=f.read() # tu log ki jaga content bhi likh sakta hai matlab file ka name ya content dono chalta hai

if ("python"in log):
     print("Yes python is present")
else:
     print("No python is not present")     

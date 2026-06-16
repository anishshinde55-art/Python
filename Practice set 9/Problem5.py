words=["Donkey","bad","ghanda"]

with open("file.txt","r") as f:
    content=f.read()
for word in words: # ye use kiya kyu ki replace()str ko replace karta hai list ko nahi 
   
    contentnew=content.replace(word,"#"*len(word))

with open("file.txt","w") as f:
    f.write( contentnew)
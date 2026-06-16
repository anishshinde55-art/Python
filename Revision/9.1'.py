with open("poem.txt","r") as f:
    f.read()
    if("twinkle".lower() in f.read()):
        print("Hai bhai")
    else:
        print("nahi hai bhai")

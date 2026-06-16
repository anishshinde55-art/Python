def pattern(n):
    if(n==0):
        return
    print("")
    print("*"*n,end="")
    pattern(n-1)
print(pattern(3))


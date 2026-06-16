def greatest(a,b,c):
    if(a>b and b>c):
        return ("a is greatest")
    if(b>a and b>c):
        return ("b is greatest")
    if(c>a and c>b):
        return ("c is greatest")
    
d=greatest(5,6,7)
print(d)        
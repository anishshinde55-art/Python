from functools import reduce
l=[1,2,3,4444,567888,990000,8765545,677,55]

def greater(a,b):
    if (a>b):
        return a
    return b 
print(reduce(greater,l))
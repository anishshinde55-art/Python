from functools import reduce
l=[1,2,3,4,5]

square = lambda x:x*x

sqlist = map(square,l)
print(list(sqlist))
#Map basically ek function humein chalana hai sarre element ke liye toh hum use karte hai

#filter
def even(n):
    if(n%2==0):
        return True
    return False

onlyEven=filter(even,l)
print(list(onlyEven))

#Filter creates a list of items for which the function returns true.

#Reduce Example
def sum(a,b):
    return a+b
mul=lambda x,y:x*y    
print(reduce(sum,l))
print(reduce(mul,l))
#reduce() is used to apply a function repeatedly to elements of a list and reduce them to a single value.
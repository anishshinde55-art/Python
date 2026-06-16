def divisible5(n):
    if(n%5==0):
        return True
    return False

a=[1,2,3,4444,567888,990000,8765545,677,55]
f=list(filter(divisible5,a))
print(f)

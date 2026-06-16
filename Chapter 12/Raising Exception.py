a=int(input('enter a number:'))
b=int(input('enter second number:'))


if(b==0):
    raise ZeroDivisionError("Hey are program is not meant to divide by zero")
else:
  print(f"The division a/b is {a/b}")
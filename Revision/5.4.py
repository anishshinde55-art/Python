s = set()
s.add(20)
s.add(20.0)
s.add('20') 
print(len(s))
#Although int and float are different types, they are equal if their numeric values are same.
#Equality between int and float applies in all Python operations, not just sets.
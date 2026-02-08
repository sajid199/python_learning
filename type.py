a = 3
b = float(a)  # Convert integer to float
print(type(b))   # <class 'float'> -> Number with decimal
print(type(a))   # <class 'int'> -> Number without decimal  
c = str(a)  # Convert integer to string
print(type(c))   # <class 'str'> -> Sequence of characters
d = list(c)  # Convert string to list of characters

print(type(d))   # <class 'list'> -> Ordered, mutable collection
print(d)         # Output: ['3'] -> List containing the character '3'   
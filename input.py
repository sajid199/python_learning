a = input ("Enter a number: ")
b = input( "Enter b number: ")

print( "Sum of a and b is: ",a+b) # here a and b are treated as strings, so the output will be concatenation of a and b. For example, if a=10 and b=5, the output will be "105" instead of 15.
print( "Sum of a and b is: ", int(a) + int(b)) # Output: Sum of a and b is: 15 (if a=10 and b=5)
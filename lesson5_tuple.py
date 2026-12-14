#  tuple  it's same as list but "Tuple is immutable"  we can't change the tuple's element 
#  when we create tuple, we use parenthesis 

# in tuple we can store diffrent type of data.

a = ("a", 1, 2, "b", "m", "bye")
print(a)
print(type(a))

# TUPLE slicing 
print(a[1:7])
print(a[-1:0]) # this will not print anything        empty tuple as in output
print(a[-1:0:-1])  # this will print the elements in reverse 
print(a[-1:-5])    #empty tuple
print(a[-1:-5:-1])

print(a[-5:-1])
print(a[-5:])

# tuple indexing 
print("index number:", a[1])
b = a[5]
print(b)
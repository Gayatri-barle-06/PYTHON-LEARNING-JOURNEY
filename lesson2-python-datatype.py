""" now we learn datatype """
# data types are the type of data that helps to store multiple types informetion in our program 
# it helps to know about which kind of data is stored 

#  we don't need to defind the datatype in python its detect at run time 

""" In this file we learn datatypeta decleration"""

""" int data type 
its store single data at a time 
its store integer values 
(... -2,-1,0,1,2,....)"""

# int
a = 4
print(a)
print(type(a))

# float
_A = 5.4
print(_A)
print(type(_A))

# string (str)
_a = "PYTHON"
print(_a)
print(type(_a))

# boolean (bool)
aa = True 
print(type(aa))

# compex 

C = 4-5j
print(C)
print(type(C))

""" This data types are store multiple data at a time
 and that data can be diffrent from eacth types"""

# set 
b = {3, 5, 4.6, "raju"}
print(b)
print(type(b))

# its not accessable by indexing 
# it can be changed (mutable)

# dictionary dict (mapping)
student = {
    "name" : "raju",
    "age"  : 21,
    "city" : "raipur"    
}
print(student)
print(type(student))


# list 
c = [1,2,5.1,'raju']
print(c)
print(type(c))

# tuple 
d = (1,3,5.1,'radha')
print(d)
print(type(d))

"""now we learnt it how we can define the variables and datatypes """
# now we can learn how we access, manupulate the data  and also learn those meethod that helps to intract with data

"""starting from string datatype"""

course = 'PYTHON LANGUAGE'
# accessing by index value 
print(course[-1])     # -1 is a index value of last letter of the word 
print(course[0])      # 0 is a index value of first letter of the word 
print(course[5]) 

# accessing by for loop 
for x in course:
#   print(x, end="")  # its print the values in vertical line --
   print(x)  #its print the values in horizontal line |

# accessing by slicing  (slicing that means a small pice of the data)
print(course[0:4]) 
print(course[0:-1])
print(course[-3:-1])
print(course[::-1])  # its reverse the python into nohtyp 
print(course[::2])   # stepping means its not count first value its count the value from second number 
print(course[-1:0])  # its printing nothing bcz their directiona are opposite -1 is never riches 0  thats impossible 

# METHODS OF STRING DATATYPE 

print(len(course))         # it counting space "LEN()" IS A METHOD OF STRING
print(course.lower())      # it converts the value into small letters 
print(course.upper())      # it converts  the value into big / upper case lettters 
print()


#  binary datatype 
""" there are three types of binary datatype 
1 bytes
2 bytearray
3 memoryview
"""
# bytes

B1 = b"bytess"
print(type(B1))
bb1 =bytes([68,67,66,65])
print(bb1)
print(type(bb1))
butf = "hello".encode('utf-8')
print(type(butf))

#  bytearray 

B2 = bytearray(b'gayatri')
print(type(B2))
bb2 = bytearray("hello", "utf-8")
print(type(bb2))
ba_encode = bytearray("hello".encode("utf-8"))
print(type(ba_encode))


# memoryview

mv = memoryview(b"hello")
print(type(mv))

# range 

R = range(0)
print(R)
print(type(R))

#  nonetype 

N = None
print(N)
print(type(N))


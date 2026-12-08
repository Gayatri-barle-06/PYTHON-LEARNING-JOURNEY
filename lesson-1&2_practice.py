#  practice secsion 

# q-1 write a program, create list and count the repeated value and remove it from the list but their is a condition that is you have to not delete the first one.
 
# appling this in integer value 
number = [ 1,2,3,4,5,6,3,7,8,3]
# we can delete the exact number but i need the index value so-
print(len(number))
print(number)
print(number.count(3))
for index, value in enumerate(number):
    print(index, value)

print(number.pop(6))
print(number)
print(len(number))

"""we have 3 repeated values of 3. after removing second number of 3 
we need to know the third number of 3 so, we againe write code of loop """

for index, valuee in enumerate(number):
    print(index, valuee)
# now we get the index number is 8 

# now we deleting last one 
print(number.pop(8))
print(number)
print(len(number))

word = "GAYATRI BARLE"
print(len(word))
print(word.count("A"))
print(word)

"""Write the code to get: (a) the number 6, (b) the number 7, 
(c) the full second row, (d) the number 1 using negative indexing."""

m = [[1, 2, 3],
     [4, 5, 6],
     [7, 8, 9]]

print(m[1][2], m[2][0], m[1], m[-3][-3])

""" Write a program that prints the ASCII value of 
each character of the word "Gayatri"."""


name = "Gayatri"
for a in name:
    print(a, ord(a))

""" 2. Write a program: Given data = [5, 2, 9, 2, 7, 2],
 find all the indices where 2 appears. (Hint: .index() with start, or enumerate.)"""

nums = [7, 1, 7, 3, 7, 9]
for a, b in enumerate(nums):
    if b == 7:
        print(a)

word = "PYTHON"
for a in word:
    print(a, ord(a))    # ord() this function is used for getting unicode number of any character

unicode = 80,89,84,72,79,78
for a in unicode: 
    print(a,chr(a))    # chr() through this funtion we can print charaters by their unicode number 

wordd = "PyThOn"
for a in wordd:
    if 65 <= ord(a) <= 90:   
        print(a, ord(a))


Num = [8,2,10,3,9,4,5,6]
print(Num)
print(Num[2])
a = Num.sort()  # this code returns None 
print(Num.sort())
print(a)

for a in range(65, 91):
    print(chr(a), end = "  ")

alpha = "ABCDEFGHIJKLMNoPQRSTUVWXYZ"
for a in alpha:
    print(ord(a))
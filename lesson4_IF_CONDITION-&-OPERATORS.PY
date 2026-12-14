#  NOW WE LEARN "IF CONDITION"  AND "OPERATORS"

# OPERATORS 
""" ( +, -, *, /, <, >, ==, =!, <=, >=, and, or, not)"""

# addition 
from ast import For
from itertools import count
import re


print(4+5)
a = 9
b = 6
print(a + b)
print(f"first number: {a} second number: {b}: ", a + b )

#  substraction

print(5-10)
aa = 8
bb = 5
print(aa - bb)
print(f"first number: {aa} - second number: {bb}: ", aa - bb)


#   IF condition  with comparsion operators

""" syntax
if CONDITON:                     BASIC SYNTAX
    CODE BLOCK OF IF
"""

if 18 > 10:
    print("hello world")

# if with variables

A = 9 
B = 10
if A < B:
    print("10 is greater then 9")

# if with logical operators (and, or, not )

if a <= 18 and  b <= 18:
    print("hello")

# membership operator ( in, not in ) it's used with sequance data like string, list, tuple etc.

if "a" in "gayatri":
    print("hello gayatri")


if "e" in "gayatri":          # this will work but not printing anything
    print("hello gayatri")

# identity operators (is, is not) they are mostly used in None

x = None
if x is None:
    print("No value yet")

# truthy & faulsy ( in this method we don't need any operators python checks, is it empty or not).

word = "software engeenir"
if word:                       # this will print the arrgument pass bcz string value is not empty.
    print(word)

wordd = ""
if wordd:                       # this will not print any thing bcz the string value is empty that means python assume it false.
    print(wordd)

#  isdigit() function thats return true or false

word1 = "pytho000n6"
if word1.isdigit():
    print(word1)

word1 = "123456"
if word1.isdigit():     # it's run when all values are numbers 
    print(word1)


#  Q3. Write a program: a number n is given. Print Positive, Negative or Zero.

# num_check = int(input("enter your number: "))      # input function or type conversion concept applied here 
# if num_check > 0:
#     print("the number is positive")
# elif num_check < 0:
#     print("the number is negative")
# else:
#     print("the given number is zero")


# check even or odd number 

# even_odd = int(input("enter your number: "))
# if even_odd % 2 == 0:
#     print("the enter number is even.")
# else:
#     print("the enter number is odd.")


word = "1g3h4t5f5yeju7"
for a in word:
    if a.isdigit():
        print(a)
        

# For word = "1g3h4t5f5yeju7", print the sum of all digits. Careful: a is text, so you need int(a) before adding. (Hint: start with total = 0.

result = 0
for a in word:
    if a.isdigit():
        result = result + int(a)
print(result)

# For word = "1g3h4t5f5yeju7", count how many digits are there.
count=0
for a in word: 
    if a.isalpha():
        count = count + 1
print(count)

# For word1 = "fjoeifeifjefer5f4er6geg4gt54rg", count how many letters are vowels. (You already know in "aeiou".)

word1 = "fjoeifeifjefer5f4er6geg4gt54rg"
for a in word1:
    if a.isalpha():
        print(a)

total = 0
for a in word1:
    if a in "oie":
        print(a)
        total = total + 1
print(total)

# For nums = [10, 15, 20, 25, 30], find the sum of only the even numbers.
nums = [10, 15, 20, 25, 30]
for a in nums:
    if a % 2 == 0:
        print(a)
        total = total + a
print(total)
"""now in this file we will learn datatype's data access methods """

#  there are some ways to access data by there category 

#  its use for sequencial data type 

#  1 indexing (positive & negative )


listt = [ 85 ,22,41,50,85,95,69,49]
print(listt)
print(type(listt))

#  1st way positive indexing

print(listt[0])
# print(listt[8])  this code generate "indexerror" bcz its out of range 
print(listt[5])
print(len(listt)) # this will print the length of list 

fruites = ["apple", "banana", "coconut", "pineapple", "grapas", 'mango']
print(fruites)
print(type(fruites))
print(len(fruites))
print(fruites[3])

# 2nd negative indexing

family = ["parents", "grandparents", "siblings", "brother", "sister"]
print(family)
print(type(family))
print(len(family))
print(family[-1])
print(family[-4]) 

# 3rd slicing 

boys_name = [ "rudra", "lakesh", "arnav", "veer", "raghu"]
print(boys_name)
print(type(boys_name))
print(len(boys_name))
# in slicing there are also have positive and negative slicing 
print(boys_name[0:5])           
print(boys_name[0:5:2])   # left to right by default printing
print(boys_name[2:4]) 
# negative slicing 
print(boys_name[-1])
print(boys_name[-4])
print(boys_name[-4:-1])     
print(boys_name[-2:])
print(boys_name[-4:])

print(boys_name[-1:0])  # this will print nothing 
print(boys_name)
print(boys_name[0:-1])   #this code print the list's elements

print(boys_name[-1:-4:-1])   # right to left jisme step value ki need hoti hai 
print(boys_name[-1:-5])  # 2 values hi print hogi kyunki stop value isme print nahi hoti hai isliye sirf do name hi as a output aaya hai 

print(boys_name[-1:-7:-2])

# for copying the list 
print(boys_name[:])

# for reversing the list 
print(boys_name[::-1])


#  there is a slicing changing or deleting 
boys_name[2:4] = ["raju", "raman"]
print(boys_name)

boys_name[1:2] = []    # deleting elements from the list 
print(boys_name)

boys_name[4:5] = ["lakesh", " raghav"]
print(boys_name)

#  if we want to add values in exact place then we can do it by slicing start or end's value can be same then its possible 
boys_name[0:0] = ["ranjan", "raj", "aman"]
print(boys_name)

#  itration loop 

x = [1,2,3,4,5,6,7,8,9]
for i in x[0:4]:         # we can combine all the method of accessing data with itration(for loop)
    print(i)

# nested list (matrix)
students = [ 
    ["rajan", 21, "raipur"],
    ["kunti", 22, "manipur"],
    ["radha", 21, "vrindavan"],
    ["piya", 20, "raipur"], 
    ["kajal", 25, "pune"]
]

# data accessing method for 
print(students)

for x in students:
    print(x)


# matrix data access
print(students[3][0])   #its use for accessing single value 

print(students[1][0:4])  # or """matrix with slicing"""
print(students[3])


numbers = [1,2,2,3,5,8,2,5,6,2,]
print(numbers.count(2))
print(numbers.index(2))


# enumerate() with list 

for  a, b in enumerate(numbers):   #syntax- for loop_var_name in enumerate(list_var_name):
     print(a,b)

nums = [10,25,30,45,50,65]
for b,a in enumerate(nums):
    if a%2 == 0:
        print(b,a, end=" ")


for a ,b in enumerate(numbers):
    if b == 2:
        print(a, b)


fruits = [ "apple", "banana", "mango"]
for a, b in enumerate(fruits, start = True):
     print(f"{a}. {b}")

# FUNCTION 
""" syntax of function 
def function_name():
    function code block
"""
# def is a keyword in python 
# in funtion peranthesis we can define it in two ways 1 without arrgument, 2 with arrgument 

def wellcome():                                  # without arrgument
    print("hello, my dear")
    print("wellcome to GAYATRI'S PYTHON WORLD!!") 

wellcome()

def wlc_msg(name):                                    # with arrgument 
    print(f"wellcome my friend {name}.")

wlc_msg("gayatri")
print(wlc_msg("purva"))

# function with return statment
 
def square(a):
    return a * a       # whenever any method return anything then we need to store it 

a = square(2)
print(a)
print(square(2))

"""
• Agar function ke andar pehle se print() likha hai → use bas wlc_msg("purva") likhkar call karein (dobara print() ke andar na daalein).
• Agar function ke andar return likha hai → tab use print(square(2)) ya variable a = square(2) mein use karein.
"""
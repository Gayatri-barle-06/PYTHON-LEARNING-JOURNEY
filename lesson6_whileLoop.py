#  5 se lekar 1 tak ulti ginti print kare.

a = 1
while a <= 6:
    print("number", a)
    a = a+1
print("loop khtam")

# Reverse Counting

b = 5
while b >= 1:
    print("number:", b)
    b -=1

print("while loop end")

#  secret word 
# word = ""
# while word != "python":
#     aa = input("enter any alphabet till the game not end : ")
#     word == "pthon"

# guessing number
secrete_number = 0
while secrete_number != 7:
    secrete_number = int(input("enter your guessed number: "))
    if secrete_number == 7:
        print("congratulation, you get the right number: ",secrete_number)
        break
    else:
        print("oh oh guess the number again!")    
print("game over, you win the game, yeyyyy!!")
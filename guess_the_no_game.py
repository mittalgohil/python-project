# name = "Mittal"

# for i in name:
#     print (i , end=" ")

# n = int(input("Enter The Number: "))
# i = 1
# while (i<=10):
#     print (n," X ", i , " = ", n*i)
#     i += 1

import random as rm
n=rm.randint(1,100)
i=1
c = int(input("Guess your num: "))
while n != c:
    if c > 100:
        print("Please enter number between 1 to 100 ")
        break
    else: 
        if n < c:
            print ("Guess lower no please")
            # c = int(input("Guess your num: "))
        else:
            print ("Guess higher no please")
        c = int(input("Guess your num: "))
    
        i += 1
print("Your guess is correct.....")
print ("Your no of attempts is: ", i)

import random
system_num = int(random.randint(1,40))

while True:
    user_num = int(input("enter the number : "))
    if(system_num==user_num):
        print("you won")
        break

    elif(system_num<user_num):
        print("your number is so high")

    else:
        print("your number is less")       
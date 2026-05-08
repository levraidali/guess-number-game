from random import*
def guess_number():
    a=randint(1,100)
    c=1
    num=input("guess a number between 1 and 100")
    while not(num.isdecimal()):
        num=input("you must input a valid number")
        
    while  c==1:
        if int(num) ==a:
            print("you won ")
            c=0
        elif int(num)>a:
            print("you're heigh")
            num=input("guess a number between 1 and 100")
        else:
            print("low")
            num=input("guess a number between 1 and 100")
    ch=input("want you to play again y/n")
    while ch.upper()!="Y" and ch.upper()!="N":
        ch=input("whrite y or n")
    if ch.upper()=="Y":
        guess_number()
    else:
        print("have a good day")
guess_number()
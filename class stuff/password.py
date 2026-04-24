import random

passcode = []

yn = 'n'

char = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

n = int(input("quantos caracteres?"))

def password():
    global choose
    choose = random.randint(1,72)
    

while yn != "s":
    
    for i in range(n):
        password()
        passcode.append(char[choose])

    print("".join(passcode))

    yn = input("está feliz com essa senha? (s/n)")
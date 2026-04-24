
def gen_pass(n):
    import random
    
    passcode = ""

    

    char = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

    
                
    for i in range(n):
        choose = random.randint(0,71)
        passcode += char[choose]

    return passcode

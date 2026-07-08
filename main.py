import random
pas = '+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890'

len = input("whats is the length of your pasword?")
made=""
for i in range(int(len)):
    rand = random.choice(pas)
    
    made += rand
    
print(made)
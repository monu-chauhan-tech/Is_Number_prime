import math 

def is_prime(num):
    if num <= 1 :
        return False
    if num == 2 :
        return True
    if num % 2 == 0 :
        return False
    

    square_root = int(math.sqrt(num))
    for i in range(3,square_root + 1,2):
        if num % i == 0:
            return False
    return True
user_input = int(input("enter an integer"))

if is_prime(user_input):
    print(f"{user_input} is a prime number")
else:
    print(f"{user_input} is not a prime number")

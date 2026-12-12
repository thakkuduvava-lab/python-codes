# Program 43: Password Generator
import random
import string
n = int(input("Password length: "))
chars = string.ascii_letters + string.digits + "!@#$%^&*"
print("Password:", "".join(random.choice(chars) for _ in range(n)))

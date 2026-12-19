# Import random and string modules for generating passwords
import random
import string

# Read password length (n) and number of passwords (k) from input
n = int(input("Enter n:"))
k = int(input("Enter k:"))

# Create a pool of allowed characters: digits, lowercase, and uppercase letters
characters = string.ascii_letters + string.digits

# Generate and print k passwords of length n
for _ in range(k):
    password = ''.join(random.choice(characters) for _ in range(n))
    print(password)

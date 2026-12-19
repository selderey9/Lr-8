# Import required modules for file path operations and time formatting
import os.path
import time
print("Файли тут:", os.listdir())
# Read the filename from standard input
filename = input("Enter here:")

# Get the last modification time, format it, and print the result
print("Last modified: %s" % time.ctime(os.path.getmtime(filename)))

# Get the creation time, format it, and print the result
print("Created: %s" % time.ctime(os.path.getctime(filename)))

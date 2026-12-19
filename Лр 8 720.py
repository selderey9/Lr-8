import os  # Import the os module to interact with the operating system

# Read the input string and split it by spaces into a list of filenames
filenames = input("Input:").split()

# Loop through each filename in the list
for name in filenames:
    # Check if the file exists in the current directory and print True or False
    print(os.path.isfile(name))

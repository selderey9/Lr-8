import os

# Iterate through all items in the current working directory
for item in os.listdir("."):
    # Check if the item is a directory or a file
    if os.path.isdir(item):
        print(f"[Directory] {item}")
    else:
        print(f"[File]      {item}")

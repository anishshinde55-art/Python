import os

# Specify the directory path you want to list
directory_path = "/New folder"

# Get the list of entries in the directory
contents = os.listdir(directory_path)

# Print each entry
print(f"Contents of '{directory_path}':")
for entry in contents:
    print(entry)


import hashlib
import os

def hash_file(filename):
    sha256 = hashlib.sha256()
    with open(filename, 'rb') as f:
        while True:
            # Read in 4KB blocks (Task 3.1 requirement)
            block = f.read(4096)
            if not block:
                break
            sha256.update(block)
    return sha256.hexdigest()

# Create a dummy file
with open("lab3.txt", "w") as f:
    f.write("Integrity check important file.")

# Original Hash
h_original = hash_file("lab3.txt")
print(f"Original: {h_original}")

# Task 3.2: Modify file by 1 byte
with open("lab3.txt", "a") as f:
    f.write("!") # Append 1 byte

# New Hash
h_modified = hash_file("lab3.txt")
print(f"Modified: {h_modified}")

if h_original != h_modified:
    print("Integrity Violation Detected!")
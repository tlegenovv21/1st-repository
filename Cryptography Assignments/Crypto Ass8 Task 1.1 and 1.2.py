import hashlib

def get_hash(input_string):
    # Step 1: Encode string to bytes
    encoded = input_string.encode('utf-8')
    # Step 2: Compute SHA-256 and return hex
    return hashlib.sha256(encoded).hexdigest()

# Task 1.1 Execution
s1 = input("Enter string 1: ")
h1 = get_hash(s1)
print(f"Hash 1: {h1}")

# Task 1.2 Execution
s2 = input("Enter string 2: ")
h2 = get_hash(s2)
print(f"Hash 2: {h2}")

if h1 == h2:
    print("Hashes are EQUAL.")
else:
    print("Hashes are DIFFERENT.")
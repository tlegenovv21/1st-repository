import hashlib
import os

password = "supersecretpass"

# Task 4.1: Insecure
unsalted = hashlib.sha256(password.encode()).hexdigest()
print(f"Unsalted: {unsalted}")

# Task 4.2: Secure (Salted)
# Generate random 16-byte salt
salt = os.urandom(16)
# Combine salt + password
salted_input = salt + password.encode()
secure_hash = hashlib.sha256(salted_input).hexdigest()

print(f"Salt (Hex): {salt.hex()}")
print(f"Salted Hash: {secure_hash}")
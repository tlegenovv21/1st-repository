import hashlib
import time

data = b"A" * 10000000 # 10 MB of data

# Measure SHA-256
start = time.time()
sha2 = hashlib.sha256(data).hexdigest()
sha2_time = time.time() - start

# Measure SHA3-256
start = time.time()
sha3 = hashlib.sha3_256(data).hexdigest()
sha3_time = time.time() - start

print(f"SHA-256 Time: {sha2_time:.4f}s")
print(f"SHA3-256 Time: {sha3_time:.4f}s")
print(f"SHA-2 Hex: {sha2[:10]}...")
print(f"SHA-3 Hex: {sha3[:10]}...")
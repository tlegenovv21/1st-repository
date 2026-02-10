import hashlib


def count_diff_bits(hex1, hex2):
    # Convert hex to integer
    n1 = int(hex1, 16)
    n2 = int(hex2, 16)
    # FIX: Convert to binary string and count '1's (works on all Python versions)
    return bin(n1 ^ n2).count('1')


# Task 2.1
msg1 = "hello"
msg2 = "hellp"  # 'o' changed to 'p' (small change)

h1 = hashlib.sha256(msg1.encode()).hexdigest()
h2 = hashlib.sha256(msg2.encode()).hexdigest()

diff = count_diff_bits(h1, h2)
print(f"Differing bits: {diff} out of 256")
print(f"Percentage: {(diff / 256) * 100:.2f}%")

# Task 2.2 (Avalanche Experiment)
print("\n--- Avalanche Experiment ---")
print(f"Base: {msg1}")
for i in range(5):
    # Create a slightly modified string (simulating bit flips)
    mod_msg = msg1[:i] + chr(ord(msg1[i]) + 1) + msg1[i + 1:]

    h_mod = hashlib.sha256(mod_msg.encode()).hexdigest()
    d = count_diff_bits(h1, h_mod)

    print(f"Change char {i}: {d} bits differ")
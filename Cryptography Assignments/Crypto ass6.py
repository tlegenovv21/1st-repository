import random

def generate_keys(p, q):
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 65537
    d = pow(e, -1, phi)
    return ((e, n), (d, n))

def encrypt(m, pub_key):
    e, n = pub_key
    return pow(m, e, n)

def decrypt(c, priv_key):
    d, n = priv_key
    return pow(c, d, n)

p, q = 61, 53
pub, priv = generate_keys(p, q)
m = 42
c = encrypt(m, pub)
decrypted_m = decrypt(c, priv)

print(f"Original: {m}, Cipher: {c}, Decrypted: {decrypted_m}")
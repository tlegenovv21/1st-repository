import hmac
import hashlib

secret = b'my_secret_key'
message = b'transfer $100'

# Vulnerable method (Conceptual - simplistic view)
# attacker could theoretically extend this output.
vuln_mac = hashlib.sha256(secret + message).hexdigest()

# Secure Method (Task 5.2)
# HMAC handles the inner/outer padding automatically
secure_mac = hmac.new(secret, message, hashlib.sha256).hexdigest()

print(f"Vulnerable MAC: {vuln_mac}")
print(f"Secure HMAC:    {secure_mac}")
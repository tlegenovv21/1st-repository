ilyas = input("Enter text to encrypt: ")
a = int(input("Enter key a: "))
b = int(input("Enter key b: "))

result = ""

for ch in ilyas.upper():
    if ch.isalpha():
        x = ord(ch) - 65
        result += chr((a * x + b) % 26 + 65)
    else:
        result += ch

print(result)
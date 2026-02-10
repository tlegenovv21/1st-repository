alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

key = input("Enter 26-letter substitution key: ").upper()
ilyas = input("Enter text to encrypt: ")

result = ""

for ch in ilyas.upper():
    if ch.isalpha():
        result += key[alphabet.index(ch)]
    else:
        result += ch

print(result)
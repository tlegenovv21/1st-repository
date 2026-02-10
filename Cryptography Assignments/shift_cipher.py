ilyas = input("The text to encrypt: ")
shift_key = int(input("Enter shift key: "))

result = ""

for ch in ilyas.upper():
    if ch.isalpha():
        result += chr((ord(ch) - 65 + shift_key) % 26 + 65)
    else:
        result += ch

print(result)

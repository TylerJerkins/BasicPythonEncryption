## This is a simple implementation of a Caesar cipher in Python. The Caesar cipher is a type of substitution cipher in which each letter in the plaintext is shifted a certain number of places down or up the alphabet.
cipherIndex = int(input("Enter the cipher index (number of positions to shift): "))
unencryptedText = input("Enter the text to encrypt: ")
encryptedText = ""

for char in unencryptedText:
    if char.isalpha():
        # Determine the ASCII value of the character
        asciiValue = ord(char)
        # Shift the ASCII value by the cipher index
        shiftedValue = asciiValue + cipherIndex
        # Convert the shifted value back to a character
        encryptedChar = chr(shiftedValue)
        # Append the encrypted character to the result
        encryptedText += encryptedChar
    else:
        # If the character is not a letter, append it as is
        encryptedText += char

print("Unencrypted Text:", unencryptedText)
print("Encrypted Text:", encryptedText)

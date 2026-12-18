message = 3
n = 51
e = 5 
cipher_text = pow(message, e, n) ## Raises message to the power of e, then divides the result by n and returns the remainder

print("Cipher Text:", cipher_text)

d = 13
decrypted_text = pow(cipher_text, d, n) ## Raises cipher_text to the power of d, then divides the result by n and returns the remainder
print("Decrypted Text:", decrypted_text)

message = input("What would you like to send?> ")
text_values = [ord(char) for char in message] ## Converts each character in the message to its corresponding ASCII values in a list
print("Unencrypted Text Values:", text_values)

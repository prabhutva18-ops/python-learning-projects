import random
import string

chars = string.ascii_letters + string.digits + string.punctuation
chars = list(chars)
keys = chars.copy()

random.shuffle(keys)


#ENCRYPTION
plain_text = input("Enter the text to encrypt: ")
cipher_text = ""
for char in plain_text:
    index = chars.index(char)
    cipher_text += keys[index]

print("Encrypted Text: ", cipher_text)

#DECRYPTION
cipher_text = input("Enter the text to decrypt: ")
plain_text = ""
for key in cipher_text:
    index = keys.index(key)
    plain_text += chars[index]

print("Decrypted Text: ", plain_text)
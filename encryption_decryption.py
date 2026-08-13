# Import required modules for the encryption/decryption program
import random
import string

# Create a list of all characters (letters, digits, and punctuation)
chars = string.ascii_letters + string.digits + string.punctuation
chars = list(chars)

# Create a copy of chars to use as the encryption key
keys = chars.copy()

# Randomly shuffle the keys list to create an encryption mapping
random.shuffle(keys)


# ENCRYPTION SECTION
# Get the plain text from the user that needs to be encrypted
plain_text = input("Enter the text to encrypt: ")

# Initialize empty string to store the encrypted text
cipher_text = ""

# Iterate through each character in the plain text
for char in plain_text:
    # Find the index of the current character in the original chars list
    index = chars.index(char)
    # Replace it with the character at the same index in the shuffled keys list
    cipher_text += keys[index]

# Display the encrypted text
print("Encrypted Text: ", cipher_text)

# DECRYPTION SECTION
# Get the encrypted text from the user that needs to be decrypted
cipher_text = input("Enter the text to decrypt: ")

# Initialize empty string to store the decrypted text
plain_text = ""

# Iterate through each character in the cipher text
for key in cipher_text:
    # Find the index of the current character in the shuffled keys list
    index = keys.index(key)
    # Replace it with the character at the same index in the original chars list
    plain_text += chars[index]

# Display the decrypted text
print("Decrypted Text: ", plain_text)
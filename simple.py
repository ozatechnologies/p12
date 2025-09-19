import ktptw as ktp

# Take input from user
plain_text = input("Enter plain text: ")
key_input = input("Enter permutation key (e.g. 3 1 2): ")

# Convert key into list of integers
key = [int(x) for x in key_input.split()]

# Encrypt the text
cipher_text = ktp.encrypt(plain_text, key)
print("Encrypted Text:", cipher_text)

# Decrypt the text
decrypted_text = ktp.decrypt(cipher_text, key)
print("Decrypted Text:", decrypted_text)

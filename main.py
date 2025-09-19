# main.py
import ktptw as kt

def suggest_block_sizes(text_length):
    """
    Suggest possible block sizes (divisors of text length).
    """
    sizes = [i for i in range(2, text_length + 1) if text_length % i == 0]
    return sizes if sizes else [text_length]

# --- MAIN PROGRAM ---

# Take text input
plain_text = input("Enter plain text: ")
plain_text = plain_text.replace(" ", "")  # remove spaces
text_length = len(plain_text)

print(f"\nYour text length (no spaces) = {text_length}")

# Suggest valid block sizes
valid_sizes = suggest_block_sizes(text_length)
print("👉 You can choose a block size (key length) from:", valid_sizes)

# Show example keys
for size in valid_sizes:
    example_key = " ".join(str(i) for i in range(1, size + 1))
    print(f"➡ Example key for block size {size}: {example_key}")

# Take key from user
key_input = input("\nNow enter your permutation key (e.g. 3 1 2): ")

# Convert string to list of integers
try:
    key = [int(x) for x in key_input.split()]
except ValueError:
    print("❌ Invalid key: must be numbers separated by spaces.")
    exit()

# Validate key
if not kt.validate_key(key):
    print("❌ Invalid key: must be a proper permutation of numbers 1 to", len(key))
    exit()

print("✅ Using Key:", key)

# Encrypt
cipher_text = kt.encrypt(plain_text, key)
print("\n🔒 Encrypted text:", cipher_text)

# Decrypt
decrypted_text = kt.decrypt(cipher_text, key)
print("🔓 Decrypted text:", decrypted_text)

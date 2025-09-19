# keyed_transposition.py
# Module for Keyed Transposition Cipher

def encrypt(plain_text, key):
    """
    Encrypt plain text using keyed transposition.
    :param plain_text: text to encrypt
    :param key: list of integers (permutation key)
    """
    plain_text = plain_text.replace(" ", "")
    block_size = len(key)

    # Pad with 'X' to fill last block
    while len(plain_text) % block_size != 0:
        plain_text += "X"

    cipher_text = ""
    for i in range(0, len(plain_text), block_size):
        block = plain_text[i:i+block_size]
        encrypted_block = "".join(block[key[j] - 1] for j in range(block_size))
        cipher_text += encrypted_block

    return cipher_text


def decrypt(cipher_text, key):
    """
    Decrypt cipher text using keyed transposition.
    :param cipher_text: text to decrypt
    :param key: list of integers (permutation key)
    """
    block_size = len(key)
    plain_text = ""

    # Build inverse key
    inverse_key = [0] * block_size
    for i, k in enumerate(key):
        inverse_key[k - 1] = i

    for i in range(0, len(cipher_text), block_size):
        block = cipher_text[i:i+block_size]
        decrypted_block = "".join(block[inverse_key[j]] for j in range(block_size))
        plain_text += decrypted_block

    # Remove padding
    return plain_text.rstrip("X")


def validate_key(key):
    """
    Validate that the key is a proper permutation.
    """
    n = len(key)
    return sorted(key) == list(range(1, n + 1))

""" Practical 10 - Collision Technique """

import hashlib

def generate_secure_hash(text_input):
    encoded_bytes = text_input.encode('utf-8')
    sha256_object = hashlib.sha256(encoded_bytes)
    return sha256_object.hexdigest()

print("--- Testing Collision Resistance ---")
hash1 = generate_secure_hash("apple")
hash2 = generate_secure_hash("apples")
print(f"Hash for 'apple' : {hash1}")
print(f"Hash for 'apples': {hash2}")

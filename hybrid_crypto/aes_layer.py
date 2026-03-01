from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

def generate_key_from_bits(bits):

    key = bytes(bits[:16])
    return key

def encrypt_message(key, message):

    cipher = AES.new(key, AES.MODE_EAX)
    ciphertext, tag = cipher.encrypt_and_digest(message.encode())

    return cipher.nonce, ciphertext

def decrypt_message(key, nonce, ciphertext):

    cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)
    return cipher.decrypt(ciphertext).decode()
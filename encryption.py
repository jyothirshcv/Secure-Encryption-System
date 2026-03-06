import base64
import time


def encrypt_data(data: bytes, key: str) -> bytes:
    start = time.time()
    key_bytes = key.encode()
    encrypted = bytearray()

    for i in range(len(data)):
        encrypted.append(data[i] ^ key_bytes[i % len(key_bytes)])

    encoded = base64.b64encode(encrypted)
    print("Encryption Time:", round(time.time() - start, 5), "seconds")
    return encoded


def decrypt_data(data: bytes, key: str) -> bytes:
    start = time.time()
    key_bytes = key.encode()
    decoded = base64.b64decode(data)
    decrypted = bytearray()

    for i in range(len(decoded)):
        decrypted.append(decoded[i] ^ key_bytes[i % len(key_bytes)])

    print("Decryption Time:", round(time.time() - start, 5), "seconds")
    return decrypted

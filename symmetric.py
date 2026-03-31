from cryptography.fernet import Fernet

def main():
    print("=== SYMMETRIC ENCRYPTION (AES/Fernet) ===")

    # --- Generate Symmetric Key ---
    key = Fernet.generate_key()
    cipher = Fernet(key)

    print(f"Key Used:\n{key.decode()}\n")

    # --- Input Message ---
    message = "Hello, this is a symmetric encryption test!"
    print(f"Input Message:\n{message}\n")

    # --- Encrypt ---
    encrypted = cipher.encrypt(message.encode())
    print(f"Encrypted Output:\n{encrypted.decode()}\n")

    # --- Decrypt ---
    decrypted = cipher.decrypt(encrypted).decode()
    print(f"Decrypted Output:\n{decrypted}\n")

if __name__ == "__main__":
    main()

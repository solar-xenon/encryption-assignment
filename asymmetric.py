from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes

def main():
    print("=== ASYMMETRIC ENCRYPTION (RSA) ===")

    # --- Generate RSA Keys ---
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )
    public_key = private_key.public_key()

    # --- Show Keys ---
    pem_private = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )

    pem_public = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )

    print("Private Key:\n")
    print(pem_private.decode())

    print("Public Key:\n")
    print(pem_public.decode())

    # --- Input Message ---
    message = "Hello, this is an RSA encryption test!"
    print(f"Input Message:\n{message}\n")

    # --- Encrypt with Public Key ---
    encrypted = public_key.encrypt(
        message.encode(),
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    print(f"Encrypted Output (bytes):\n{encrypted}\n")

    # --- Decrypt with Private Key ---
    decrypted = private_key.decrypt(
        encrypted,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    print(f"Decrypted Output:\n{decrypted.decode()}\n")

if __name__ == "__main__":
    main()

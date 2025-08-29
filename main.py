from cryptography.fernet import Fernet
import os

# Generate or load a key
def load_key():
    """
    Loads the key from key.key file or generates one if it doesn't exist.
    """
    if os.path.exists("key.key"):
        with open("key.key", "rb") as key_file:
            key = key_file.read()
    else:
        key = Fernet.generate_key()
        with open("key.key", "wb") as key_file:
            key_file.write(key)
    return key

# Encrypt password
def encrypt_password(password, fernet):
    return fernet.encrypt(password.encode())

# Decrypt password
def decrypt_password(encrypted_password, fernet):
    return fernet.decrypt(encrypted_password).decode()

# Save encrypted passwords to file
def save_password(service, encrypted_password):
    with open("passwords.txt", "ab") as f:
        f.write(service.encode() + b":" + encrypted_password + b"\n")

# Load and decrypt all passwords
def load_passwords(fernet):
    if not os.path.exists("passwords.txt"):
        print("No passwords saved yet.")
        return
    with open("passwords.txt", "rb") as f:
        lines = f.readlines()
        for line in lines:
            service, encrypted_password = line.strip().split(b":")
            try:
                decrypted_password = decrypt_password(encrypted_password, fernet)
                print(f"Service: {service.decode()}, Password: {decrypted_password}")
            except Exception as e:
                print(f"Error decrypting password for {service.decode()}: {e}")

def main():
    key = load_key()
    fernet = Fernet(key)
    while True:
        print("\nPassword Vault")
        print("1. Add a password")
        print("2. View passwords")
        print("3. Exit")
        choice = input("Choose an option: ")
        
        if choice == "1":
            service = input("Enter service name: ")
            password = input("Enter password: ")
            encrypted_password = encrypt_password(password, fernet)
            save_password(service, encrypted_password)
            print("Password saved successfully!")
        
        elif choice == "2":
            load_passwords(fernet)
        
        elif choice == "3":
            break
        
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()

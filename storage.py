import os
from encryption import encrypt_data, decrypt_data

VAULT_FILE = "data/vault.dat"

def save_password(app, username, password):
    entry = f"{app}|{username}|{password}\n"
    encrypted = encrypt_data(entry)

    with open(VAULT_FILE, "ab") as f:
        f.write(encrypted + b"\n")

def load_passwords():
    if not os.path.exists(VAULT_FILE):
        return []

    passwords = []
    with open(VAULT_FILE, "rb") as f:
        for line in f:
            decrypted = decrypt_data(line.strip())
            app, user, pwd = decrypted.split("|")
            passwords.append((app, user, pwd))
    return passwords

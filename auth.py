import hashlib
import os

MASTER_FILE = "data/master.key"

def set_master_password(password):
    hashed = hashlib.sha256(password.encode()).hexdigest()
    with open(MASTER_FILE, "w") as f:
        f.write(hashed)

def verify_master_password(password):
    if not os.path.exists(MASTER_FILE):
        set_master_password(password)
        return True

    with open(MASTER_FILE, "r") as f:
        stored_hash = f.read()

    return stored_hash == hashlib.sha256(password.encode()).hexdigest()

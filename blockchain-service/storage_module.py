import os
import hashlib
import uuid
from db import get_db_connection

STORAGE_BASE_DIR = os.getenv('STORAGE_BASE_DIR', '/mnt/cloud-storage')

def calculate_file_hash(file_bytes):
    return hashlib.sha256(file_bytes).hexdigest()

def save_file_to_disk(file_bytes, filename):
    if not os.path.exists(STORAGE_BASE_DIR):
        os.makedirs(STORAGE_BASE_DIR, exist_ok=True)

    unique_filename = f"{uuid.uuid4().hex}_{filename}"
    file_path = os.path.join(STORAGE_BASE_DIR, unique_filename)

    with open(file_path, 'wb') as f:
        f.write(file_bytes)

    return file_path
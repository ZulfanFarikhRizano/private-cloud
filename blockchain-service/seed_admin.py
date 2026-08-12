import os
from werkzeug.security import generate_password_hash
from db import get_db_connection

def seed_admin_user():
    username = os.getenv('ADMIN_INITIAL_USERNAME', 'admin')
    password = os.getenv('ADMIN_INITIAL_PASSWORD', 'adminpassword123')

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT id FROM users WHERE username = %s", (username,))
    existing = cursor.fetchone()

    if not existing:
        password_hash = generate_password_hash(password)
        cursor.execute(
            "INSERT INTO users (username, password_hash, role) VALUES (%s, %s, %s)",
            (username, password_hash, 'Admin')
        )
        conn.commit()
        print(f"User Admin default '{username}' berhasil dibuat.")

    cursor.close()
    conn.close()

if __name__ == "__main__":
    seed_admin_user()
from db import get_db_connection

def check_permission(user_id, file_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Cek apakah pemilik file
    cursor.execute("SELECT owner_id FROM files WHERE id = %s", (file_id,))
    file = cursor.fetchone()
    if file and file['owner_id'] == user_id:
        cursor.close()
        conn.close()
        return True

    # Cek tabel izin akses
    cursor.execute(
        "SELECT can_read FROM access_permissions WHERE file_id = %s AND shared_with_user_id = %s",
        (file_id, user_id)
    )
    permission = cursor.fetchone()
    cursor.close()
    conn.close()

    return permission and permission['can_read'] == 1
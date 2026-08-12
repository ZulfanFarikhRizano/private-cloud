from db import get_db_connection

def log_audit(actor_id, action, target_type=None, target_id=None, details=None, ip_address=None):
    conn = get_db_connection()
    cursor = conn.cursor()
    query = """
        INSERT INTO audit_logs (actor_id, action, target_type, target_id, details, ip_address)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    cursor.execute(query, (actor_id, action, target_type, target_id, details, ip_address))
    conn.commit()
    cursor.close()
    conn.close()
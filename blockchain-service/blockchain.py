import hashlib
import json
import time
from db import get_db_connection

class PrivateBlockchain:
    def __init__(self):
        pass

    def calculate_hash(self, index, previous_hash, timestamp, action, actor_id, file_id, file_hash_snapshot, proof_of_work):
        value = f"{index}{previous_hash}{timestamp}{action}{actor_id}{file_id}{file_hash_snapshot}{proof_of_work}"
        return hashlib.sha256(value.encode('utf-8')).hexdigest()

    def get_latest_block(self):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM blockchain_ledger ORDER BY index_id DESC LIMIT 1")
        latest = cursor.fetchone()
        cursor.close()
        conn.close()
        return latest

    def add_block(self, action, actor_id, file_id=None, file_hash_snapshot=None):
        latest_block = self.get_latest_block()
        if latest_block:
            previous_hash = latest_block['block_hash']
        else:
            previous_hash = "0" * 64  # Genesis Block

        timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
        proof_of_work = 0

        # Simple Proof of Work (Private Chain Hashing)
        new_hash = self.calculate_hash(0, previous_hash, timestamp, action, actor_id, file_id, file_hash_snapshot, proof_of_work)

        conn = get_db_connection()
        cursor = conn.cursor()
        query = """
            INSERT INTO blockchain_ledger 
            (block_hash, previous_hash, action, actor_id, file_id, file_hash_snapshot, proof_of_work)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        cursor.execute(query, (new_hash, previous_hash, action, actor_id, file_id, file_hash_snapshot, proof_of_work))
        conn.commit()
        cursor.close()
        conn.close()
        return new_hash

    def verify_chain(self):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM blockchain_ledger ORDER BY index_id ASC")
        blocks = cursor.fetchall()
        cursor.close()
        conn.close()

        for i in range(1, len(blocks)):
            current = blocks[i]
            previous = blocks[i - 1]

            if current['previous_hash'] != previous['block_hash']:
                return False, f"Rantai terputus pada blok index #{current['index_id']}"

        return True, "Blockchain valid dan terverifikasi."
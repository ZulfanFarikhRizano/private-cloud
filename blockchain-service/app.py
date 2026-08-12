import os
import uuid
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
from db import get_db_connection
from auth import token_required, generate_token
from blockchain import PrivateBlockchain
from audit_module import log_audit
from storage_module import calculate_file_hash, save_file_to_disk
from access_module import check_permission
from seed_admin import seed_admin_user

app = Flask(__name__)
CORS(app)
bc = PrivateBlockchain()

@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE username = %s AND is_active = 1", (username,))
    user = cursor.fetchone()
    cursor.close()
    conn.close()

    if user and check_password_hash(user['password_hash'], password):
        token = generate_token(user['id'], user['username'], user['role'])
        log_audit(user['id'], 'LOGIN_SUCCESS', 'user', user['id'], 'User berhasil login', request.remote_addr)
        return jsonify({'token': token, 'role': user['role'], 'username': user['username']})

    return jsonify({'message': 'Username atau password salah!'}), 401

@app.route('/api/files/upload', methods=['POST'])
@token_required
def upload_file(current_user):
    if 'file' not in request.files:
        return jsonify({'message': 'Tidak ada file diunggah'}), 400

    file = request.files['file']
    file_bytes = file.read()
    file_hash = calculate_file_hash(file_bytes)
    file_path = save_file_to_disk(file_bytes, file.filename)

    file_id_str = uuid.uuid4().hex

    conn = get_db_connection()
    cursor = conn.cursor()
    query = """
        INSERT INTO files (file_id, filename, owner_id, file_size, mime_type, file_hash, stored_path)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    cursor.execute(query, (file_id_str, file.filename, current_user['user_id'], len(file_bytes), file.mimetype, file_hash, file_path))
    conn.commit()
    inserted_id = cursor.lastrowid
    cursor.close()
    conn.close()

    # Catat ke Ledger Blockchain
    bc.add_block(action='FILE_UPLOAD', actor_id=current_user['user_id'], file_id=inserted_id, file_hash_snapshot=file_hash)
    log_audit(current_user['user_id'], 'FILE_UPLOAD', 'file', inserted_id, f"File {file.filename} diunggah", request.remote_addr)

    return jsonify({'message': 'File berhasil diunggah dan tercatat di blockchain', 'file_id': file_id_str}), 201

@app.route('/api/auditor/verify', methods=['GET'])
@token_required
def verify_blockchain(current_user):
    is_valid, msg = bc.verify_chain()
    return jsonify({'is_valid': is_valid, 'message': msg})

if __name__ == '__main__':
    try:
        seed_admin_user()
    except Exception as e:
        print("Warning: Gagal menyemai user admin:", e)
    app.run(host='0.0.0.0', port=5000)
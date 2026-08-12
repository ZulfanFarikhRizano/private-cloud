import os
import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv('MYSQL_HOST', 'mysql'),
        user=os.getenv('MYSQL_USER', 'cloud_user'),
        password=os.getenv('MYSQL_PASSWORD', 'cloudpassword123'),
        database=os.getenv('MYSQL_DATABASE', 'cloud_storage'),
        port=int(os.getenv('MYSQL_PORT', 3306))
    )
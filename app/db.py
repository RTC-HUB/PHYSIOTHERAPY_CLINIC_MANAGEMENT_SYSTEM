import mysql.connector
from mysql.connector import pooling
from app.config import load_config

db_config = load_config()

connection_pool = pooling.MySQLConnectionPool(
    pool_name="physioclinic_pool",
    pool_size=5,
    pool_reset_session=True,
    host=db_config["host"],
    user=db_config["user"],
    password=db_config["password"],
    database=db_config["database"],
    port=int(db_config["port"])
)

def get_connection():
    return connection_pool.get_connection()

def execute_query(query, params=None):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(query, params or ())
    conn.commit()
    cursor.close()
    conn.close()

def fetch_one(query, params=None):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(query, params or ())
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result

def fetch_all(query, params=None):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(query, params or ())
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result

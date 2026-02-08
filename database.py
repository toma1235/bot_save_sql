#SELECT - extracts data from a database
#UPDATE - updates data in a database
#DELETE - deletes data from a database
#INSERT INTO - inserts new data into a database
#CREATE DATABASE - creates a new database
#ALTER DATABASE - modifies a database
#CREATE TABLE - creates a new table
#ALTER TABLE - modifies a table
#DROP TABLE - deletes a table
#CREATE INDEX - creates an index (search key)
#DROP INDEX - deletes an index


import mysql.connector
from config import DB_HOST, DB_NAME,DB_PASSWORD,DB_USER

def get_connection():
    conn = mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )
    print("CONNESSO")
    return conn


def save_user(user_id, username, email, password):
    conn = get_connection()
    cursor = conn.cursor()

    query = "INSERT INTO users (user_id, username, email, password) VALUES (%s, %s, %s, %s)"
    values = (user_id, username, email, password)

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()
    


def user_exists(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    # Cerchiamo l'ID specifico
    query = "SELECT user_id FROM users WHERE user_id = %s"
    cursor.execute(query, (user_id,))
    
    # fetchone() restituisce la riga se esiste, altrimenti None
    result = cursor.fetchone()

    cursor.close()
    conn.close()

    return result is not None # Ritorna True se esiste, False se non esiste




import mysql.connector
#import mysql-connector-python
 
config_of_db = {
    "host": "127.0.0.1",
    "user": "root",
    "password": "S@ndip198",
    "database": "users_db"
}
 
conn = None
 
def connect_to_db():
    # db connection
    global conn
    if conn is None or not conn.is_connected():
        conn = mysql.connector.connect(**config_of_db)
        if conn.is_connected():
            print("Connected to MySQL database")
        else:
            print("notconnected")
    return conn

def close_connection():
    global conn
    if conn and conn.is_connected():
        conn.close()
        conn = None
        print("Connection closed")

connect_to_db()
close_connection()
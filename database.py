import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="6j-ad9.h.filess.io",
        user="FAST_API_stickmill",
        password="d01b87f5be3b51fd156591124e61f317298535c4",
        database="FAST_API_stickmill",
        port=3307
    )

def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS leads (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            email VARCHAR(200),
            industry VARCHAR(100),
            status VARCHAR(20))
            """)

    conn.commit()
    conn.close()
    print("Table 'leads' created or already exists")

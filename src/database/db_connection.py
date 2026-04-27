from telegram import Update
import mysql.connector
import config


def create_connection():
    connection = None
    try:
        connection = mysql.connector.connect(
            host=config.HOST,
            user=config.USER,
            password=config.PASSWORD,
            database=config.NAME
        )
    except mysql.connector.Error as e:
        print(f"The error '{e}' occurred")
        # await Update.message.reply_text(f"❌ A database error occurred: {str(e)}")
    return connection


def setup_database():
    connection = create_connection()
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            telegram_id BIGINT UNIQUE,
            name VARCHAR(255),
            receipt TEXT,
            phone VARCHAR(20),
            email VARCHAR(255),
            age INT,
            guardian VARCHAR(255),
            guardian_phone VARCHAR(20),
            validated BOOLEAN DEFAULT FALSE
        )
    """)
    connection.commit()
    cursor.close()
    connection.close()
    print("Database setup completed successfully.")

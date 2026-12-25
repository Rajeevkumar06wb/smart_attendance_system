
import mysql.connector
from mysql.connector import Error


def connect_database():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Rajeev@2026",
            database="SmartAttendanceDB",
            port=3307
        )

        if connection.is_connected():
            print("Database Connected Successfully!")
            return connection

    except Error as e:
        print("Database Connection Failed!")
        print("Error:", e)

    return None


if __name__ == "__main__":
    db = connect_database()

    if db:
        db.close()
        print("Database Connection Closed.")

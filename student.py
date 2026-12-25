import mysql.connector


def add_student():
    # Tumhara existing add_student code
    pass


def view_students():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Rajeev@2026",
            database="SmartAttendanceDB",
            port=3307
        )

        cursor = connection.cursor()
        cursor.execute("SELECT * FROM students")
        records = cursor.fetchall()

        print("\n========== STUDENT RECORDS ==========")

        for student in records:
            print("-------------------------------------")
            print("Student ID:", student[0])
            print("Name:", student[1])
            print("Roll Number:", student[2])
            print("Course:", student[3])
            print("Email:", student[4])

        print("\nTotal Students:", len(records))

        cursor.close()
        connection.close()

    except mysql.connector.Error as error:
        print("Error:", error)


if __name__ == "__main__":
    view_students()
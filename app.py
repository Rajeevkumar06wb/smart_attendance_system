from flask import Flask, render_template
from database import connect_database

app = Flask(
    __name__,
    template_folder="static/templates",
    static_folder="static"
)


@app.route("/")
def dashboard():

    connection = connect_database()
    total_students = 0

    if connection:
        cursor = connection.cursor()
        cursor.execute("SELECT COUNT(*) FROM students")
        result = cursor.fetchone()

        total_students = result[0]

        cursor.close()
        connection.close()

    return render_template(
        "index.html",
        total_students=total_students
    )


if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# Create database
def create_table():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            branch TEXT
        )
    """)

    conn.commit()
    conn.close()

# Homepage
@app.route("/")
def home():
    return render_template("index.html")

# Receive and save student details
@app.route("/submit", methods=["POST"])
def submit():

    data = request.get_json()

    name = data["name"].strip()
    branch = data["branch"].strip()

    if not name or not branch:
        return jsonify({"message": "Please fill all fields!"}), 400

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students (name, branch) VALUES (?, ?)",
        (name, branch)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Student details saved successfully!"
    })

# Display all students
@app.route("/students", methods=["GET"])
def get_students():

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    conn.close()

    return jsonify(students)


# Delete a student
@app.route("/delete/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Student deleted successfully!"})

# run application
if __name__ == "__main__":
    create_table()
    app.run(debug=True)



from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)
app.secret_key = "student-app-secret-key"

# DATABASE VM configuration. Change DB_HOST to your VM2 IP.
DB_HOST = "192.168.56.102"
DB_PORT = 3306
DB_USER = "studentapp"
DB_PASSWORD = "Student@123"
DB_NAME = "student_db"


def get_db_connection():
    return mysql.connector.connect(
        host=DB_HOST, port=DB_PORT, user=DB_USER,
        password=DB_PASSWORD, database=DB_NAME
    )


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        age = request.form.get("age", "").strip()
        email = request.form.get("email", "").strip()
        contact = request.form.get("contact", "").strip()
        address = request.form.get("address", "").strip()
        qualification = request.form.get("qualification", "").strip()
        course = request.form.get("course", "").strip()
        gender = request.form.get("gender", "").strip()

        if not all([name, age, email, contact, address, qualification]):
            flash("Please fill in all required fields.", "error")
            return render_template("index.html")
        try:
            age = int(age)
            if age < 1 or age > 100:
                raise ValueError
        except ValueError:
            flash("Please enter a valid age between 1 and 100.", "error")
            return render_template("index.html")

        conn = cursor = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO students
                (name, age, email, contact, address, qualification, course, gender)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, (name, age, email, contact, address, qualification, course, gender))
            conn.commit()
            return redirect(url_for("success", name=name))
        except Error as e:
            print("Database error:", e)
            flash("Database connection failed. Check VM2 and DB_HOST.", "error")
            return render_template("index.html")
        finally:
            if cursor: cursor.close()
            if conn and conn.is_connected(): conn.close()

    return render_template("index.html")


@app.route("/success")
def success():
    return render_template("success.html", name=request.args.get("name", "Student"))


@app.route("/students")
def students():
    conn = cursor = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT id, name, age, email, contact, address,
                   qualification, course, gender, created_at
            FROM students ORDER BY id DESC
        """)
        records = cursor.fetchall()
        return render_template("students.html", students=records)
    except Error as e:
        print("Database error:", e)
        flash("Database connection failed. Check VM2 and DB_HOST.", "error")
        return render_template("students.html", students=[])
    finally:
        if cursor: cursor.close()
        if conn and conn.is_connected(): conn.close()


if __name__ == "__main__":
    # 0.0.0.0 makes Flask reachable through the Application VM IP.
    app.run(host="0.0.0.0", port=5000, debug=True)

from flask import Flask, request, jsonify, send_from_directory
import mysql.connector
from datetime import date

app = Flask(__name__)

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Hari@666",
        database="attendance_db"
    )

@app.route("/")
def home():
    return send_from_directory(".", "frontend.html")


@app.route("/add", methods=["POST"])
def add_attendance():

    data = request.json

    name = data["name"].strip()
    roll = data["roll"].strip()
    attendance_date = data["date"]
    status = data["status"]

    if not name or not roll:
        return jsonify({"message": "Enter student details"}), 400

    if status not in ["Present", "Absent"]:
        return jsonify({"message": "Invalid status"}), 400

    try:
        date.fromisoformat(attendance_date)
    except (ValueError, TypeError):
        return jsonify({"message": "Invalid date"}), 400

    db = get_db()
    cursor = db.cursor()

    cursor.execute(
        """INSERT INTO attendance
        (student_name, roll_number, attendance_date, status)
        VALUES (%s, %s, %s, %s)""",
        (name, roll, attendance_date, status)
    )

    db.commit()

    cursor.close()
    db.close()

    return jsonify({
        "message": "Attendance saved successfully"
    })


@app.route("/attendance", methods=["GET"])
def get_attendance():

    search = request.args.get("search", "")

    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute(
        """SELECT * FROM attendance
        WHERE student_name LIKE %s
        OR roll_number LIKE %s
        ORDER BY attendance_date DESC, id DESC""",
        ("%" + search + "%", "%" + search + "%")
    )

    records = cursor.fetchall()

    cursor.execute(
        "SELECT COUNT(*) FROM attendance"
    )
    total = cursor.fetchone()["COUNT(*)"]

    cursor.execute(
        "SELECT COUNT(*) FROM attendance WHERE status='Present'"
    )
    present = cursor.fetchone()["COUNT(*)"]

    cursor.execute(
        "SELECT COUNT(*) FROM attendance WHERE status='Absent'"
    )
    absent = cursor.fetchone()["COUNT(*)"]

    cursor.close()
    db.close()

    return jsonify({
        "records": records,
        "total": total,
        "present": present,
        "absent": absent
    })


@app.route("/delete/<int:id>", methods=["DELETE"])
def delete_attendance(id):

    db = get_db()
    cursor = db.cursor()

    cursor.execute(
        "DELETE FROM attendance WHERE id=%s",
        (id,)
    )

    db.commit()

    cursor.close()
    db.close()

    return jsonify({
        "message": "Record deleted successfully"
    })


if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, render_template, request, redirect, url_for, flash
from database import get_connection, init_db

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
init_db()

def grade_for(marks):
    if marks >= 90: return "A+"
    if marks >= 80: return "A"
    if marks >= 70: return "B"
    if marks >= 60: return "C"
    if marks >= 40: return "D"
    return "F"

def valid_values(form):
    name = form.get("name", "").strip()
    email = form.get("email", "").strip().lower()
    course = form.get("course", "").strip()
    try:
        marks = float(form.get("marks", 0))
        attendance = float(form.get("attendance", 0))
    except ValueError:
        raise ValueError("Marks and attendance must be numeric.")
    if not name or not email or not course:
        raise ValueError("Please fill in all required fields.")
    if not 0 <= marks <= 100 or not 0 <= attendance <= 100:
        raise ValueError("Marks and attendance must be between 0 and 100.")
    return name, email, course, marks, attendance, grade_for(marks)

@app.route("/")
def dashboard():
    conn = get_connection()
    total = conn.execute("SELECT COUNT(*) FROM students").fetchone()[0]
    avg_marks = conn.execute("SELECT AVG(marks) FROM students").fetchone()[0] or 0
    avg_att = conn.execute("SELECT AVG(attendance) FROM students").fetchone()[0] or 0
    recent = conn.execute("SELECT * FROM students ORDER BY id DESC LIMIT 5").fetchall()
    conn.close()
    return render_template("index.html", total=total, avg_marks=round(avg_marks, 1),
                           avg_att=round(avg_att, 1), recent=recent)

@app.route("/students")
def students():
    search = request.args.get("q", "").strip()
    conn = get_connection()
    records = conn.execute(
        "SELECT * FROM students WHERE name LIKE ? OR email LIKE ? OR course LIKE ? ORDER BY id DESC",
        (f"%{search}%", f"%{search}%", f"%{search}%")
    ).fetchall()
    conn.close()
    return render_template("students.html", students=records, search=search)

@app.route("/students/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        try:
            values = valid_values(request.form)
            conn = get_connection()
            conn.execute("INSERT INTO students (name,email,course,marks,attendance,grade) VALUES (?,?,?,?,?,?)", values)
            conn.commit()
            conn.close()
            flash("Student added successfully.", "success")
            return redirect(url_for("students"))
        except ValueError as e:
            flash(str(e), "error")
        except Exception:
            flash("That email may already be registered. Please use a unique email.", "error")
    return render_template("student_form.html", student=None, page_title="Add student")

@app.route("/students/<int:student_id>/edit", methods=["GET", "POST"])
def edit_student(student_id):
    conn = get_connection()
    student = conn.execute("SELECT * FROM students WHERE id=?", (student_id,)).fetchone()
    if not student:
        conn.close()
        flash("Student record not found.", "error")
        return redirect(url_for("students"))
    if request.method == "POST":
        try:
            values = valid_values(request.form)
            conn.execute("UPDATE students SET name=?,email=?,course=?,marks=?,attendance=?,grade=? WHERE id=?",
                         (*values, student_id))
            conn.commit()
            conn.close()
            flash("Student details updated.", "success")
            return redirect(url_for("students"))
        except ValueError as e:
            flash(str(e), "error")
        except Exception:
            flash("That email may already belong to another student.", "error")
    conn.close()
    return render_template("student_form.html", student=student, page_title="Edit student")

@app.route("/students/<int:student_id>/delete", methods=["POST"])
def delete_student(student_id):
    conn = get_connection()
    conn.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()
    conn.close()
    flash("Student record deleted.", "success")
    return redirect(url_for("students"))

if __name__ == "__main__":
    app.run(debug=True)

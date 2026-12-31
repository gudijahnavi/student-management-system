# Student Management System

A clean, responsive student records website built with **Python, Flask, SQLite, HTML and CSS**.

## Features
- Dashboard with total students, average marks and average attendance
- Create, read, update and delete student records (CRUD)
- Store name, email, course, marks, attendance and calculated grade
- Search records by name, email or course
- SQLite persistent storage
- Responsive, aligned dashboard and forms
- Input validation for marks and attendance (0–100)

## Run locally
1. Install Python 3 and VS Code.
2. Open this folder in VS Code.
3. In the terminal run:

   ```bash
   python -m pip install -r requirements.txt
   python app.py
   ```

4. Open http://127.0.0.1:5000 in your browser.

The `students.db` database is created automatically on first run.

## Grade scale
- 90–100: A+
- 80–89.9: A
- 70–79.9: B
- 60–69.9: C
- 40–59.9: D
- Below 40: F

## Resume project summary
Developed a responsive Student Management System using Python, Flask and SQLite to manage student details, marks, attendance and grades. Implemented CRUD operations, search functionality, automatic grade calculation, dashboard summaries and persistent database storage.

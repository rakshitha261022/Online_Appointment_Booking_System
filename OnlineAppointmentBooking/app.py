"""
======================================================================
 Online Appointment Booking System for Patients
 Backend: Python Flask + SQLite
 ----------------------------------------------------------------
 This is a beginner-friendly Flask application. Every route is kept
 simple and commented so it is easy to explain during a project
 viva / demo.
======================================================================
"""

import sqlite3
import os
import re
from datetime import datetime, date
from flask import Flask, render_template, request, redirect, url_for, session, flash, g

# ----------------------------------------------------------------
# App configuration
# ----------------------------------------------------------------
app = Flask(__name__)
app.secret_key = "hospital_secret_key_2024"   # used to sign session cookies

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "hospital.db")

# Default admin credentials (as required by the project)
ADMIN_EMAIL = "admin@gmail.com"
ADMIN_PASSWORD = "admin123"


# ----------------------------------------------------------------
# Database Helper Functions
# ----------------------------------------------------------------
def get_db():
    """Return a database connection stored on Flask's 'g' object
    so that only one connection is used per request."""
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row  # allows access like row['name']
    return g.db


@app.teardown_appcontext
def close_db(exception):
    """Close the database connection at the end of every request."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Create tables and insert sample doctors if the database file
    does not exist yet. This runs automatically the first time the
    app is started."""
    first_time = not os.path.exists(DB_PATH)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""CREATE TABLE IF NOT EXISTS patients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER NOT NULL,
        gender TEXT NOT NULL,
        mobile TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL
    )""")

    cur.execute("""CREATE TABLE IF NOT EXISTS doctors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        specialization TEXT NOT NULL,
        experience INTEGER NOT NULL,
        available_days TEXT NOT NULL,
        fee INTEGER NOT NULL
    )""")

    cur.execute("""CREATE TABLE IF NOT EXISTS appointments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id INTEGER NOT NULL,
        doctor_id INTEGER NOT NULL,
        appointment_date TEXT NOT NULL,
        appointment_time TEXT NOT NULL,
        problem TEXT,
        status TEXT DEFAULT 'Pending',
        FOREIGN KEY (patient_id) REFERENCES patients(id),
        FOREIGN KEY (doctor_id) REFERENCES doctors(id)
    )""")

    cur.execute("""CREATE TABLE IF NOT EXISTS contact (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        message TEXT NOT NULL
    )""")

    conn.commit()

    # Insert sample doctors only the first time the DB is created
    if first_time:
        doctors = [
            ('Dr. Ramesh Kumar', 'General Physician', 10, 'Mon, Wed, Fri', 300),
            ('Dr. Anjali Sharma', 'Dentist', 7, 'Tue, Thu, Sat', 400),
            ('Dr. Vikram Singh', 'Cardiologist', 15, 'Mon, Tue, Thu', 800),
            ('Dr. Neha Verma', 'Neurologist', 12, 'Wed, Fri, Sat', 900),
            ('Dr. Suresh Rao', 'Dermatologist', 8, 'Mon, Thu, Sat', 500),
            ('Dr. Priya Nair', 'Orthopedic', 11, 'Tue, Wed, Fri', 600),
            ('Dr. Arjun Mehta', 'Pediatrician', 9, 'Mon, Tue, Wed, Fri', 350),
            ('Dr. Kavita Joshi', 'Gynecologist', 13, 'Thu, Fri, Sat', 700),
        ]
        cur.executemany(
            "INSERT INTO doctors (name, specialization, experience, available_days, fee) VALUES (?, ?, ?, ?, ?)",
            doctors
        )
        conn.commit()

    conn.close()


# ----------------------------------------------------------------
# Validation Helper Functions
# ----------------------------------------------------------------
def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def is_valid_mobile(mobile):
    return mobile.isdigit() and len(mobile) == 10


def login_required(f):
    """Decorator to protect patient-only pages."""
    def wrapper(*args, **kwargs):
        if "patient_id" not in session:
            flash("Please login to continue.", "error")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    wrapper.__name__ = f.__name__
    return wrapper


def admin_required(f):
    """Decorator to protect admin-only pages."""
    def wrapper(*args, **kwargs):
        if "admin" not in session:
            flash("Please login as admin to continue.", "error")
            return redirect(url_for("admin_login"))
        return f(*args, **kwargs)
    wrapper.__name__ = f.__name__
    return wrapper


# ----------------------------------------------------------------
# PUBLIC PAGES
# ----------------------------------------------------------------
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        if not name or not email or not message:
            flash("All fields are required.", "error")
            return redirect(url_for("contact"))

        if not is_valid_email(email):
            flash("Please enter a valid email address.", "error")
            return redirect(url_for("contact"))

        db = get_db()
        db.execute("INSERT INTO contact (name, email, message) VALUES (?, ?, ?)",
                   (name, email, message))
        db.commit()
        flash("Your message has been sent successfully!", "success")
        return redirect(url_for("contact"))

    return render_template("contact.html")


# ----------------------------------------------------------------
# PATIENT REGISTRATION / LOGIN / LOGOUT
# ----------------------------------------------------------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        age = request.form.get("age", "").strip()
        gender = request.form.get("gender", "").strip()
        mobile = request.form.get("mobile", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        # ---------- Validation ----------
        if not all([name, age, gender, mobile, email, password, confirm_password]):
            flash("All fields are required.", "error")
            return redirect(url_for("register"))

        if not age.isdigit() or int(age) <= 0:
            flash("Please enter a valid age.", "error")
            return redirect(url_for("register"))

        if not is_valid_mobile(mobile):
            flash("Mobile number must be exactly 10 digits.", "error")
            return redirect(url_for("register"))

        if not is_valid_email(email):
            flash("Please enter a valid email address.", "error")
            return redirect(url_for("register"))

        if len(password) < 6:
            flash("Password must be at least 6 characters long.", "error")
            return redirect(url_for("register"))

        if password != confirm_password:
            flash("Passwords do not match.", "error")
            return redirect(url_for("register"))

        db = get_db()
        existing = db.execute("SELECT id FROM patients WHERE email = ?", (email,)).fetchone()
        if existing:
            flash("An account with this email already exists.", "error")
            return redirect(url_for("register"))

        db.execute(
            "INSERT INTO patients (name, age, gender, mobile, email, password) VALUES (?, ?, ?, ?, ?, ?)",
            (name, int(age), gender, mobile, email, password)
        )
        db.commit()
        flash("Registration successful! Please login.", "success")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        if not email or not password:
            flash("Please enter both email and password.", "error")
            return redirect(url_for("login"))

        db = get_db()
        patient = db.execute(
            "SELECT * FROM patients WHERE email = ? AND password = ?", (email, password)
        ).fetchone()

        if patient:
            session["patient_id"] = patient["id"]
            session["patient_name"] = patient["name"]
            flash(f"Welcome back, {patient['name']}!", "success")
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid email or password.", "error")
            return redirect(url_for("login"))

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("index"))


# ----------------------------------------------------------------
# PATIENT DASHBOARD
# ----------------------------------------------------------------
@app.route("/dashboard")
@login_required
def dashboard():
    db = get_db()
    patient_id = session["patient_id"]

    patient = db.execute("SELECT * FROM patients WHERE id = ?", (patient_id,)).fetchone()

    total_appointments = db.execute(
        "SELECT COUNT(*) as cnt FROM appointments WHERE patient_id = ?", (patient_id,)
    ).fetchone()["cnt"]

    today_str = date.today().isoformat()
    upcoming_appointments = db.execute(
        """SELECT appointments.*, doctors.name as doctor_name, doctors.specialization
           FROM appointments
           JOIN doctors ON appointments.doctor_id = doctors.id
           WHERE appointments.patient_id = ? AND appointments.appointment_date >= ?
           AND appointments.status != 'Cancelled'
           ORDER BY appointments.appointment_date ASC LIMIT 5""",
        (patient_id, today_str)
    ).fetchall()

    return render_template(
        "dashboard.html",
        patient=patient,
        total_appointments=total_appointments,
        upcoming_appointments=upcoming_appointments
    )


# ----------------------------------------------------------------
# DOCTOR LIST + SEARCH
# ----------------------------------------------------------------
@app.route("/doctors")
def doctors():
    db = get_db()
    search = request.args.get("search", "").strip()

    if search:
        doctor_list = db.execute(
            """SELECT * FROM doctors WHERE name LIKE ? OR specialization LIKE ?""",
            (f"%{search}%", f"%{search}%")
        ).fetchall()
    else:
        doctor_list = db.execute("SELECT * FROM doctors").fetchall()

    return render_template("doctors.html", doctors=doctor_list, search=search)


# ----------------------------------------------------------------
# APPOINTMENT BOOKING
# ----------------------------------------------------------------
@app.route("/appointment", methods=["GET", "POST"])
@login_required
def appointment():
    db = get_db()
    doctor_list = db.execute("SELECT * FROM doctors").fetchall()

    # Pre-select doctor if coming from "Book Appointment" button on doctor card
    selected_doctor_id = request.args.get("doctor_id", "")

    if request.method == "POST":
        doctor_id = request.form.get("doctor_id", "")
        appointment_date = request.form.get("appointment_date", "").strip()
        appointment_time = request.form.get("appointment_time", "").strip()
        problem = request.form.get("problem", "").strip()

        if not doctor_id or not appointment_date or not appointment_time:
            flash("Please fill all required fields.", "error")
            return redirect(url_for("appointment"))

        # Prevent booking a past date
        try:
            chosen_date = datetime.strptime(appointment_date, "%Y-%m-%d").date()
            if chosen_date < date.today():
                flash("You cannot book an appointment in the past.", "error")
                return redirect(url_for("appointment"))
        except ValueError:
            flash("Invalid date format.", "error")
            return redirect(url_for("appointment"))

        # Prevent booking same doctor at same date & time
        conflict = db.execute(
            """SELECT id FROM appointments
               WHERE doctor_id = ? AND appointment_date = ? AND appointment_time = ?
               AND status != 'Cancelled'""",
            (doctor_id, appointment_date, appointment_time)
        ).fetchone()

        if conflict:
            flash("This doctor is already booked at the selected date and time. Please choose another slot.", "error")
            return redirect(url_for("appointment"))

        db.execute(
            """INSERT INTO appointments
               (patient_id, doctor_id, appointment_date, appointment_time, problem, status)
               VALUES (?, ?, ?, ?, ?, 'Pending')""",
            (session["patient_id"], doctor_id, appointment_date, appointment_time, problem)
        )
        db.commit()
        flash("Appointment booked successfully!", "success")
        return redirect(url_for("my_appointments"))

    return render_template("appointment.html", doctors=doctor_list, selected_doctor_id=selected_doctor_id)


# ----------------------------------------------------------------
# MY APPOINTMENTS
# ----------------------------------------------------------------
@app.route("/my-appointments")
@login_required
def my_appointments():
    db = get_db()
    appointments = db.execute(
        """SELECT appointments.*, doctors.name as doctor_name, doctors.specialization
           FROM appointments
           JOIN doctors ON appointments.doctor_id = doctors.id
           WHERE appointments.patient_id = ?
           ORDER BY appointments.appointment_date DESC""",
        (session["patient_id"],)
    ).fetchall()
    return render_template("myappointments.html", appointments=appointments)


@app.route("/cancel-appointment/<int:appointment_id>")
@login_required
def cancel_appointment(appointment_id):
    db = get_db()
    # Make sure the appointment belongs to the logged-in patient
    appt = db.execute(
        "SELECT * FROM appointments WHERE id = ? AND patient_id = ?",
        (appointment_id, session["patient_id"])
    ).fetchone()

    if appt:
        db.execute("UPDATE appointments SET status = 'Cancelled' WHERE id = ?", (appointment_id,))
        db.commit()
        flash("Appointment cancelled successfully.", "success")
    else:
        flash("Appointment not found.", "error")

    return redirect(url_for("my_appointments"))


# ----------------------------------------------------------------
# PATIENT PROFILE
# ----------------------------------------------------------------
@app.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    db = get_db()
    patient_id = session["patient_id"]

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        age = request.form.get("age", "").strip()
        gender = request.form.get("gender", "").strip()
        mobile = request.form.get("mobile", "").strip()

        if not all([name, age, gender, mobile]):
            flash("All fields are required.", "error")
            return redirect(url_for("profile"))

        if not age.isdigit() or int(age) <= 0:
            flash("Please enter a valid age.", "error")
            return redirect(url_for("profile"))

        if not is_valid_mobile(mobile):
            flash("Mobile number must be exactly 10 digits.", "error")
            return redirect(url_for("profile"))

        db.execute(
            "UPDATE patients SET name = ?, age = ?, gender = ?, mobile = ? WHERE id = ?",
            (name, int(age), gender, mobile, patient_id)
        )
        db.commit()
        session["patient_name"] = name
        flash("Profile updated successfully.", "success")
        return redirect(url_for("profile"))

    patient = db.execute("SELECT * FROM patients WHERE id = ?", (patient_id,)).fetchone()
    return render_template("profile.html", patient=patient)


# ----------------------------------------------------------------
# ADMIN LOGIN / LOGOUT
# ----------------------------------------------------------------
@app.route("/admin", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        if email == ADMIN_EMAIL and password == ADMIN_PASSWORD:
            session["admin"] = True
            flash("Welcome, Admin!", "success")
            return redirect(url_for("admin_dashboard"))
        else:
            flash("Invalid admin credentials.", "error")
            return redirect(url_for("admin_login"))

    return render_template("admin_login.html")


@app.route("/admin/logout")
def admin_logout():
    session.pop("admin", None)
    flash("Admin logged out.", "success")
    return redirect(url_for("index"))


# ----------------------------------------------------------------
# ADMIN DASHBOARD
# ----------------------------------------------------------------
@app.route("/admin/dashboard")
@admin_required
def admin_dashboard():
    db = get_db()

    total_patients = db.execute("SELECT COUNT(*) as cnt FROM patients").fetchone()["cnt"]
    total_doctors = db.execute("SELECT COUNT(*) as cnt FROM doctors").fetchone()["cnt"]
    total_appointments = db.execute("SELECT COUNT(*) as cnt FROM appointments").fetchone()["cnt"]

    today_str = date.today().isoformat()
    today_appointments = db.execute(
        "SELECT COUNT(*) as cnt FROM appointments WHERE appointment_date = ?", (today_str,)
    ).fetchone()["cnt"]

    # Data for simple chart: appointment counts grouped by status
    status_counts = db.execute(
        "SELECT status, COUNT(*) as cnt FROM appointments GROUP BY status"
    ).fetchall()

    return render_template(
        "admin_dashboard.html",
        total_patients=total_patients,
        total_doctors=total_doctors,
        total_appointments=total_appointments,
        today_appointments=today_appointments,
        status_counts=status_counts
    )


# ----------------------------------------------------------------
# ADMIN: MANAGE DOCTORS
# ----------------------------------------------------------------
@app.route("/admin/doctors", methods=["GET", "POST"])
@admin_required
def manage_doctors():
    db = get_db()

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        specialization = request.form.get("specialization", "").strip()
        experience = request.form.get("experience", "").strip()
        available_days = request.form.get("available_days", "").strip()
        fee = request.form.get("fee", "").strip()

        if not all([name, specialization, experience, available_days, fee]):
            flash("All fields are required to add a doctor.", "error")
            return redirect(url_for("manage_doctors"))

        if not experience.isdigit() or not fee.isdigit():
            flash("Experience and Fee must be numbers.", "error")
            return redirect(url_for("manage_doctors"))

        db.execute(
            "INSERT INTO doctors (name, specialization, experience, available_days, fee) VALUES (?, ?, ?, ?, ?)",
            (name, specialization, int(experience), available_days, int(fee))
        )
        db.commit()
        flash("Doctor added successfully.", "success")
        return redirect(url_for("manage_doctors"))

    doctor_list = db.execute("SELECT * FROM doctors").fetchall()
    return render_template("manage_doctors.html", doctors=doctor_list)


@app.route("/admin/doctors/edit/<int:doctor_id>", methods=["POST"])
@admin_required
def edit_doctor(doctor_id):
    db = get_db()
    name = request.form.get("name", "").strip()
    specialization = request.form.get("specialization", "").strip()
    experience = request.form.get("experience", "").strip()
    available_days = request.form.get("available_days", "").strip()
    fee = request.form.get("fee", "").strip()

    if not all([name, specialization, experience, available_days, fee]):
        flash("All fields are required.", "error")
        return redirect(url_for("manage_doctors"))

    db.execute(
        """UPDATE doctors SET name=?, specialization=?, experience=?, available_days=?, fee=?
           WHERE id=?""",
        (name, specialization, int(experience), available_days, int(fee), doctor_id)
    )
    db.commit()
    flash("Doctor updated successfully.", "success")
    return redirect(url_for("manage_doctors"))


@app.route("/admin/doctors/delete/<int:doctor_id>")
@admin_required
def delete_doctor(doctor_id):
    db = get_db()
    db.execute("DELETE FROM doctors WHERE id = ?", (doctor_id,))
    db.commit()
    flash("Doctor deleted successfully.", "success")
    return redirect(url_for("manage_doctors"))


# ----------------------------------------------------------------
# ADMIN: MANAGE PATIENTS
# ----------------------------------------------------------------
@app.route("/admin/patients")
@admin_required
def manage_patients():
    db = get_db()
    patient_list = db.execute("SELECT * FROM patients").fetchall()
    return render_template("manage_patients.html", patients=patient_list)


@app.route("/admin/patients/delete/<int:patient_id>")
@admin_required
def delete_patient(patient_id):
    db = get_db()
    db.execute("DELETE FROM patients WHERE id = ?", (patient_id,))
    db.execute("DELETE FROM appointments WHERE patient_id = ?", (patient_id,))
    db.commit()
    flash("Patient deleted successfully.", "success")
    return redirect(url_for("manage_patients"))


# ----------------------------------------------------------------
# ADMIN: MANAGE APPOINTMENTS
# ----------------------------------------------------------------
@app.route("/admin/appointments")
@admin_required
def manage_appointments():
    db = get_db()

    search_patient = request.args.get("patient", "").strip()
    search_doctor = request.args.get("doctor", "").strip()
    search_date = request.args.get("date", "").strip()

    query = """SELECT appointments.*, patients.name as patient_name, doctors.name as doctor_name
               FROM appointments
               JOIN patients ON appointments.patient_id = patients.id
               JOIN doctors ON appointments.doctor_id = doctors.id
               WHERE 1=1"""
    params = []

    if search_patient:
        query += " AND patients.name LIKE ?"
        params.append(f"%{search_patient}%")
    if search_doctor:
        query += " AND doctors.name LIKE ?"
        params.append(f"%{search_doctor}%")
    if search_date:
        query += " AND appointments.appointment_date = ?"
        params.append(search_date)

    query += " ORDER BY appointments.appointment_date DESC"

    appointment_list = db.execute(query, params).fetchall()
    return render_template(
        "manage_appointments.html",
        appointments=appointment_list,
        search_patient=search_patient,
        search_doctor=search_doctor,
        search_date=search_date
    )


@app.route("/admin/appointments/status/<int:appointment_id>/<string:new_status>")
@admin_required
def update_appointment_status(appointment_id, new_status):
    valid_statuses = ["Pending", "Accepted", "Rejected", "Completed", "Cancelled"]
    if new_status not in valid_statuses:
        flash("Invalid status.", "error")
        return redirect(url_for("manage_appointments"))

    db = get_db()
    db.execute("UPDATE appointments SET status = ? WHERE id = ?", (new_status, appointment_id))
    db.commit()
    flash(f"Appointment marked as {new_status}.", "success")
    return redirect(url_for("manage_appointments"))


@app.route("/admin/appointments/delete/<int:appointment_id>")
@admin_required
def delete_appointment(appointment_id):
    db = get_db()
    db.execute("DELETE FROM appointments WHERE id = ?", (appointment_id,))
    db.commit()
    flash("Appointment deleted successfully.", "success")
    return redirect(url_for("manage_appointments"))


# ----------------------------------------------------------------
# RUN APPLICATION
# ----------------------------------------------------------------
if __name__ == "__main__":
    init_db()   # create database & tables if they don't exist
    app.run(debug=True)

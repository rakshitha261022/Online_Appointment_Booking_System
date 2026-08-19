# Online Appointment Booking System for Patients

A simple, beginner-friendly full-stack web application that allows patients to
register, log in, browse doctors, and book appointments online. Hospital
administrators can manage doctors, patients, and appointments through a
separate admin panel.

Built using only:
- **Frontend:** HTML5, CSS3, JavaScript (no frameworks like React/Vue/Bootstrap)
- **Backend:** Python (Flask)
- **Database:** SQLite (`hospital.db`), with an equivalent `database.sql` script

---

## 1. Folder Structure

```
OnlineAppointmentBooking/
│
├── app.py                     # Main Flask application (all routes & logic)
├── requirements.txt           # Python dependencies
├── hospital.db                # SQLite database (auto-created on first run)
├── database.sql               # SQL script (schema + sample data)
├── README.md                  # This file
│
├── static/
│   ├── css/
│   │   └── style.css          # All styling (hospital blue/white/gray theme)
│   ├── js/
│   │   ├── script.js          # Navbar toggle, form validation, modals
│   │   └── chart.js           # Simple canvas bar chart for admin dashboard
│   └── images/                # (placeholder folder for future images)
│
└── templates/
    ├── _navbar.html           # Shared navigation bar (included in every page)
    ├── _footer.html           # Shared footer (included in every page)
    ├── _flash.html            # Shared flash message block
    ├── _admin_sidebar.html    # Shared admin sidebar
    ├── index.html             # Home page
    ├── register.html          # Patient registration
    ├── login.html              # Patient login
    ├── dashboard.html          # Patient dashboard
    ├── doctors.html            # Doctor list + search
    ├── appointment.html        # Book appointment form
    ├── myappointments.html     # Patient's own appointments
    ├── profile.html            # View/edit patient profile
    ├── contact.html            # Contact us form
    ├── admin_login.html        # Admin login
    ├── admin_dashboard.html    # Admin dashboard with stats + chart
    ├── manage_doctors.html     # Admin: add/edit/delete doctors
    ├── manage_patients.html    # Admin: view/delete patients
    └── manage_appointments.html# Admin: search, accept/reject/complete/delete
```

---

## 2. How to Run the Project

### Step 1: Install Python
Make sure Python 3.8+ is installed on your system. Check with:
```
python --version
```

### Step 2: Install Flask
Open a terminal inside the `OnlineAppointmentBooking` folder and run:
```
pip install flask
```
or install everything from the requirements file:
```
pip install -r requirements.txt
```

### Step 3: Run the Application
```
python app.py
```

The database (`hospital.db`) is created automatically the first time you run
the app, along with 8 sample doctors already inserted.

### Step 4: Open in Browser
Go to:
```
http://127.0.0.1:5000
```

---

## 3. Default Login Credentials

### Admin Login
- URL: `http://127.0.0.1:5000/admin`
- Email: `admin@gmail.com`
- Password: `admin123`

### Patient Login
Register a new account from the **Register** page — there are no default
patient accounts, since patient data is created by the user.

---

## 4. Features

**Patient side**
- Register / Login / Logout (with session management)
- Dashboard showing total & upcoming appointments
- Browse doctors (8 doctors across 8 specializations) with search
- Book an appointment (choose doctor, date, time, problem description)
- Conflict prevention: the same doctor cannot be double-booked for the same
  date & time
- View "My Appointments" and cancel a pending/accepted appointment
- View and edit profile
- Contact form (messages stored in the database)

**Admin side**
- Secure admin login (hardcoded default credentials, easy to change in `app.py`)
- Dashboard with total patients, total doctors, total appointments, and
  today's appointments, plus a simple JavaScript bar chart of appointment
  status distribution
- Manage Doctors: add, edit (via modal popup), delete
- Manage Patients: view all, delete
- Manage Appointments: search by patient name / doctor name / date, plus
  accept, reject, complete, or delete any appointment

**General**
- Form validation on both client (JavaScript) and server (Flask) side:
  empty fields, email format, 10-digit mobile number, password length,
  duplicate email, and appointment date/time conflicts
- Flash messages for success/error feedback
- Fully responsive design (mobile navbar toggle, responsive grids/tables)
- Clean, well-commented code suitable for explaining during a project viva

---

## 5. Database Schema

See `database.sql` for the full schema. Summary:

| Table        | Key Columns                                                                 |
|--------------|------------------------------------------------------------------------------|
| patients     | id, name, age, gender, mobile, email, password                              |
| doctors      | id, name, specialization, experience, available_days, fee                   |
| appointments | id, patient_id, doctor_id, appointment_date, appointment_time, problem, status |
| contact      | id, name, email, message                                                    |

`app.py` automatically creates these tables using the same structure when you
run the app for the first time — you do not need to manually run
`database.sql` unless you want to set up a MySQL database instead of SQLite
(a short migration note is included at the bottom of that file).

---

## 6. Notes for MCA / Student Project Viva

- The entire backend logic lives in a **single file**, `app.py`, with each
  route clearly commented and grouped by feature (public pages, patient
  auth, patient dashboard, doctors, appointments, profile, admin auth, admin
  dashboard, admin CRUD operations).
- No ORM is used — raw SQL queries via Python's built-in `sqlite3` module,
  so it's easy to explain exactly what each query does.
- Sessions are used to keep a patient (or admin) logged in; `session.clear()`
  handles logout.
- Passwords are stored in plain text in this simple version purely for
  learning purposes. In a real production system you should hash passwords
  (e.g., using `werkzeug.security.generate_password_hash`).

Enjoy exploring and demonstrating the project!

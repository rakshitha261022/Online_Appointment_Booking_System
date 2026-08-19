# 🏥 Online Appointment Booking System

A beginner-friendly **Online Appointment Booking System** developed using **Python Flask and SQLite**. The system allows patients to register, search for doctors, book appointments, manage their appointments, and update their profiles. An admin panel is also provided to manage doctors, patients, and appointments.

## 📌 Project Overview

The Online Appointment Booking System is designed to simplify the process of booking and managing hospital appointments.

Patients can create an account, log in, view available doctors, select a suitable date and time, describe their health problem, and book an appointment online.

The administrator can manage doctors, patients, and appointments through a dedicated admin dashboard.

## ✨ Features

### 👤 Patient Features

* Patient registration and login
* Email and mobile number validation
* Patient dashboard
* View available doctors
* Search doctors by name or specialization
* Book appointments
* Select appointment date and time
* Add problem/description while booking
* Prevent booking appointments in the past
* Prevent double booking of the same doctor
* View all booked appointments
* Cancel appointments
* Update patient profile
* Secure session-based authentication
* Contact form

### 👨‍⚕️ Doctor Management

Administrators can:

* Add doctors
* View doctors
* Edit doctor details
* Delete doctors
* Manage specialization
* Manage experience
* Manage available days
* Manage consultation fees

### 🛠️ Admin Features

* Admin login
* Admin dashboard
* View total patients
* View total doctors
* View total appointments
* View today's appointments
* View appointment statistics
* Manage patients
* Delete patients
* Manage appointments
* Search appointments by patient
* Search appointments by doctor
* Search appointments by date
* Change appointment status
* Delete appointments

## 🧑‍💻 Technologies Used

| Technology | Purpose                   |
| ---------- | ------------------------- |
| Python     | Backend programming       |
| Flask      | Web application framework |
| SQLite     | Database                  |
| HTML5      | Web page structure        |
| CSS3       | Styling                   |
| JavaScript | Client-side functionality |
| Jinja2     | Dynamic HTML templates    |

## 📂 Project Structure

```text
Online_Appointment_Booking_System/
│
├── OnlineAppointmentBooking/
│   ├── app.py
│   ├── database.sql
│   ├── requirements.txt
│   ├── README.md
│   │
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   ├── js/
│   │   │   ├── script.js
│   │   │   └── chart.js
│   │   └── images/
│   │
│   └── templates/
│       ├── index.html
│       ├── login.html
│       ├── register.html
│       ├── dashboard.html
│       ├── doctors.html
│       ├── appointment.html
│       ├── myappointments.html
│       ├── profile.html
│       ├── contact.html
│       │
│       ├── admin_login.html
│       ├── admin_dashboard.html
│       ├── manage_doctors.html
│       ├── manage_patients.html
│       └── manage_appointments.html
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/rakshitha261022/Online_Appointment_Booking_System.git
```

### 2. Open the Project

```bash
cd Online_Appointment_Booking_System
cd OnlineAppointmentBooking
```

### 3. Create a Virtual Environment

Windows:

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python app.py
```

The application will start on:

```text
http://127.0.0.1:5000/
```

Open this address in your web browser.

## 🗄️ Database

The application uses **SQLite** as the database.

The database contains the following main tables:

* `patients`
* `doctors`
* `appointments`
* `contact`

The application automatically creates the database and required tables when it is started for the first time.

Sample doctors are also inserted automatically during the first database initialization.

## 🔐 Admin Login

The application provides a separate admin login.

Default credentials:

```text
Email: admin@gmail.com
Password: admin123
```

> For a real-world deployment, admin credentials should be stored securely using environment variables and passwords should never be stored as plain text.

## 📅 Appointment Booking Flow

```text
Patient Registration
        ↓
Patient Login
        ↓
View Doctors
        ↓
Search / Select Doctor
        ↓
Choose Date & Time
        ↓
Enter Problem
        ↓
Book Appointment
        ↓
Appointment Status: Pending
        ↓
Admin Reviews Appointment
        ↓
Accepted / Rejected / Completed
```

## 📊 Appointment Status

The system supports the following appointment statuses:

* **Pending**
* **Accepted**
* **Rejected**
* **Completed**
* **Cancelled**

## 🔒 Validation

The application performs several validations:

* Required field validation
* Email format validation
* 10-digit mobile number validation
* Age validation
* Minimum 6-character password validation
* Password confirmation
* Duplicate email prevention
* Past appointment date prevention
* Doctor time-slot conflict prevention
* Patient authentication
* Admin authentication

## 🎯 Project Objectives

1. To provide an easy online platform for booking hospital appointments.
2. To reduce manual appointment scheduling.
3. To allow patients to search and select doctors.
4. To help administrators manage doctors and patients.
5. To provide centralized appointment management.
6. To reduce appointment conflicts through time-slot validation.
7. To improve the overall efficiency of hospital appointment management.

## 🚀 Future Enhancements

The project can be extended with:

* Password hashing
* Email/SMS appointment notifications
* Online payment integration
* Doctor login and dashboard
* Doctor availability management
* Prescription management
* Medical history
* Appointment reminders
* REST API integration
* Cloud database
* Deployment using Render, Railway, or other cloud platforms

## 🎓 Academic Project

**Project Title:** Online Appointment Booking System for Patients

**Backend:** Python Flask

**Database:** SQLite

**Frontend:** HTML, CSS, JavaScript

**Project Type:** Web Application

## 👩‍💻 Author

**Rakshitha T S**

MCA Student

Maharaja Institute of Technology Mysore

## 📄 License

This project is developed for **educational and academic purposes**.

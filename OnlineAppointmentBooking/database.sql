-- ============================================================
-- Online Appointment Booking System for Patients
-- Database Schema (SQLite compatible, also works with MySQL
-- with very minor changes - see notes at the bottom)
-- ============================================================

-- Drop tables if they already exist (useful when re-running script)
DROP TABLE IF EXISTS contact;
DROP TABLE IF EXISTS appointments;
DROP TABLE IF EXISTS doctors;
DROP TABLE IF EXISTS patients;

-- ------------------------------------------------------------
-- Table: patients
-- ------------------------------------------------------------
CREATE TABLE patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    gender TEXT NOT NULL,
    mobile TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL
);

-- ------------------------------------------------------------
-- Table: doctors
-- ------------------------------------------------------------
CREATE TABLE doctors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    specialization TEXT NOT NULL,
    experience INTEGER NOT NULL,
    available_days TEXT NOT NULL,
    fee INTEGER NOT NULL
);

-- ------------------------------------------------------------
-- Table: appointments
-- ------------------------------------------------------------
CREATE TABLE appointments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER NOT NULL,
    doctor_id INTEGER NOT NULL,
    appointment_date TEXT NOT NULL,
    appointment_time TEXT NOT NULL,
    problem TEXT,
    status TEXT DEFAULT 'Pending',
    FOREIGN KEY (patient_id) REFERENCES patients(id),
    FOREIGN KEY (doctor_id) REFERENCES doctors(id)
);

-- ------------------------------------------------------------
-- Table: contact
-- ------------------------------------------------------------
CREATE TABLE contact (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    message TEXT NOT NULL
);

-- ------------------------------------------------------------
-- Sample Data: doctors (8 doctors across different specializations)
-- ------------------------------------------------------------
INSERT INTO doctors (name, specialization, experience, available_days, fee) VALUES
('Dr. Ramesh Kumar', 'General Physician', 10, 'Mon, Wed, Fri', 300),
('Dr. Anjali Sharma', 'Dentist', 7, 'Tue, Thu, Sat', 400),
('Dr. Vikram Singh', 'Cardiologist', 15, 'Mon, Tue, Thu', 800),
('Dr. Neha Verma', 'Neurologist', 12, 'Wed, Fri, Sat', 900),
('Dr. Suresh Rao', 'Dermatologist', 8, 'Mon, Thu, Sat', 500),
('Dr. Priya Nair', 'Orthopedic', 11, 'Tue, Wed, Fri', 600),
('Dr. Arjun Mehta', 'Pediatrician', 9, 'Mon, Tue, Wed, Fri', 350),
('Dr. Kavita Joshi', 'Gynecologist', 13, 'Thu, Fri, Sat', 700);

-- ------------------------------------------------------------
-- Note for MySQL users:
-- 1. Replace "INTEGER PRIMARY KEY AUTOINCREMENT" with
--    "INT AUTO_INCREMENT PRIMARY KEY"
-- 2. Add "ENGINE=InnoDB DEFAULT CHARSET=utf8;" at the end of
--    each CREATE TABLE statement if desired.
-- 3. The rest of the syntax is fully compatible with MySQL.
-- ------------------------------------------------------------

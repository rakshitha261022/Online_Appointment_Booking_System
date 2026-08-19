/* ==============================================================
   Online Appointment Booking System - Main JavaScript
   ============================================================== */

// ---------- Mobile Navbar Toggle ----------
document.addEventListener("DOMContentLoaded", function () {
  const toggle = document.getElementById("navToggle");
  const links = document.getElementById("navLinks");

  if (toggle && links) {
    toggle.addEventListener("click", function () {
      links.classList.toggle("show");
    });
  }

  // Auto-hide flash messages after 4 seconds
  const flashes = document.querySelectorAll(".flash");
  flashes.forEach(function (flash) {
    setTimeout(function () {
      flash.style.transition = "opacity 0.5s ease";
      flash.style.opacity = "0";
      setTimeout(function () {
        flash.remove();
      }, 500);
    }, 4000);
  });

  // Set minimum date (today) on any appointment date inputs
  const dateInputs = document.querySelectorAll('input[type="date"]');
  const today = new Date().toISOString().split("T")[0];
  dateInputs.forEach(function (input) {
    input.setAttribute("min", today);
  });
});


// ---------- Registration Form Validation ----------
function validateRegisterForm() {
  const name = document.getElementById("name").value.trim();
  const age = document.getElementById("age").value.trim();
  const mobile = document.getElementById("mobile").value.trim();
  const email = document.getElementById("email").value.trim();
  const password = document.getElementById("password").value;
  const confirmPassword = document.getElementById("confirm_password").value;

  if (!name || !age || !mobile || !email || !password || !confirmPassword) {
    alert("Please fill in all fields.");
    return false;
  }

  if (isNaN(age) || Number(age) <= 0) {
    alert("Please enter a valid age.");
    return false;
  }

  const mobilePattern = /^[0-9]{10}$/;
  if (!mobilePattern.test(mobile)) {
    alert("Mobile number must be exactly 10 digits.");
    return false;
  }

  const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (!emailPattern.test(email)) {
    alert("Please enter a valid email address.");
    return false;
  }

  if (password.length < 6) {
    alert("Password must be at least 6 characters long.");
    return false;
  }

  if (password !== confirmPassword) {
    alert("Passwords do not match.");
    return false;
  }

  return true;
}


// ---------- Login Form Validation ----------
function validateLoginForm() {
  const email = document.getElementById("email").value.trim();
  const password = document.getElementById("password").value;

  if (!email || !password) {
    alert("Please enter both email and password.");
    return false;
  }
  return true;
}


// ---------- Contact Form Validation ----------
function validateContactForm() {
  const name = document.getElementById("name").value.trim();
  const email = document.getElementById("email").value.trim();
  const message = document.getElementById("message").value.trim();

  if (!name || !email || !message) {
    alert("Please fill in all fields.");
    return false;
  }

  const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (!emailPattern.test(email)) {
    alert("Please enter a valid email address.");
    return false;
  }

  return true;
}


// ---------- Appointment Form Validation ----------
function validateAppointmentForm() {
  const doctor = document.getElementById("doctor_id").value;
  const appDate = document.getElementById("appointment_date").value;
  const appTime = document.getElementById("appointment_time").value;

  if (!doctor || !appDate || !appTime) {
    alert("Please select doctor, date and time.");
    return false;
  }
  return true;
}


// ---------- Doctor Search (live filter, doctors page) ----------
function filterDoctors() {
  const input = document.getElementById("doctorSearchInput");
  const filter = input.value.toLowerCase();
  const cards = document.querySelectorAll(".doctor-card");

  cards.forEach(function (card) {
    const text = card.innerText.toLowerCase();
    card.style.display = text.includes(filter) ? "" : "none";
  });
}


// ---------- Edit Doctor Modal (admin manage doctors page) ----------
function openEditModal(id, name, specialization, experience, days, fee) {
  document.getElementById("editDoctorId").value = id;
  document.getElementById("editName").value = name;
  document.getElementById("editSpecialization").value = specialization;
  document.getElementById("editExperience").value = experience;
  document.getElementById("editDays").value = days;
  document.getElementById("editFee").value = fee;

  document.getElementById("editForm").action = "/admin/doctors/edit/" + id;
  document.getElementById("editModal").classList.add("active");
}

function closeEditModal() {
  document.getElementById("editModal").classList.remove("active");
}


// ---------- Confirm before delete / cancel actions ----------
function confirmAction(message) {
  return confirm(message || "Are you sure you want to proceed?");
}

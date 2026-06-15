# 🎓 Student Management System

A robust, production-ready Django web application for managing students, teachers, courses, attendance, and results. Built with a clean, modern, and responsive UI using Bootstrap 5 and custom CSS.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Django](https://img.shields.io/badge/Django-4.2-092E20.svg)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-7952B3.svg)
![SQLite](https://img.shields.io/badge/SQLite-003B57.svg)

---

## ✨ Features

### 🔐 Authentication & Roles
- **Role-Based Access Control:** Three distinct roles — Admin, Teacher, and Student.
- **Custom Decorators:** Secure routes strictly enforcing role permissions.
- **Smart Redirects:** Users are automatically routed to their role-specific dashboards upon login.

### 📊 Dashboards
- **Admin:** Bird's eye view with real-time statistics, Chart.js visualizations (bar & doughnut charts), and quick action links.
- **Teacher:** View assigned subjects, manage attendance, and add marks.
- **Student:** View personal attendance statistics and download report cards.

### 📚 Core Modules
- **Courses & Subjects:** Complete CRUD operations. Link subjects to specific courses, semesters, and teachers.
- **Teachers:** Manage teacher profiles and qualifications.
- **Students:** Manage student data, linked to specific courses and semesters. Includes search, filtering, and pagination.

### 📅 Attendance System
- **Take Attendance:** Teachers can easily mark present/absent for an entire class at once.
- **Attendance Reports:** Filter attendance records by course, subject, and date range.
- **Student View:** Students get a visual breakdown of their attendance percentage (color-coded progress bars).

### 📝 Results & Grading
- **Marks Entry:** Teachers can input marks out of 100.
- **Auto-Grading Logic:** Grades (A+, A, B, etc.) are automatically calculated based on entered marks.
- **PDF Report Cards:** Students can instantly generate and download a beautifully formatted PDF report card (powered by `xhtml2pdf`).

---

## 🚀 Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/student-management-system.git
cd student-management-system
```

### 2. Install dependencies
Ensure you have Python installed, then run:
```bash
pip install -r requirements.txt
```
*(Dependencies: Django, Pillow, xhtml2pdf)*

### 3. Apply database migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create an Admin user
```bash
python manage.py createsuperuser
```

### 5. Run the development server
```bash
python manage.py runserver
```
Visit `http://127.0.0.1:8000/` in your browser.

> **Important:** For the superuser to access the Admin dashboard, log into the Django Admin panel (`/admin/`), go to **Profiles**, and change the superuser's role from "Student" to "Admin".

---

## 📦 Populating Sample Data
You can easily populate the system with sample data using the built-in management command:

```bash
python manage.py import_csv
```
This will automatically parse the CSV files in the `sample_data/` folder and insert test Courses, Teachers, Subjects, and Students.

---

## 📁 Project Structure Overview

- `accounts/` - User profiles, authentication, dashboards, and role decorators.
- `courses/` & `subjects/` - Academic structure management.
- `students/` - Student CRUD and list views.
- `attendance/` - Attendance tracking and reporting.
- `results/` - Marks entry, auto-grading, and PDF generation.
- `templates/` - Modular HTML templates.
- `static/` - 700+ lines of custom CSS and vanilla JavaScript for animations and UI interactions.

---

## 🎨 UI/UX Highlights
- **Glassmorphism:** Login & Registration pages use modern frosted glass effects.
- **Responsive Layout:** Sidebar seamlessly collapses into a mobile-friendly hamburger menu.
- **Micro-interactions:** Hover effects, smooth transitions, and auto-dismissing toast notifications.

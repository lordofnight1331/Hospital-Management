# Hospital Management System (Python + MySQL)

A Hospital Management System (HMS) built with Python and MySQL that helps hospitals streamline their operations.
This project provides an easy-to-use interface for managing departments, doctors, patients, rooms, appointments, medicines, and prescriptions.

# Table of Contents

1. Features

2. Modules

3. Tech Stack

4. Installation & Setup

5. Database Schema

6. Future Enhancements

7. Contributing

# Features
1. Manage hospital departments
2. Maintain doctors and their specializations
3. Register and manage patients
4. Track room availability and occupancy
5. Book, update, and cancel appointments
6. Manage medicine inventory
7. Create and manage prescriptions
8. Add multiple prescription items linked to medicines

# Modules

Department Management – Add, update, delete, and list departments.

Doctor Management – Assign doctors to departments and manage their data.

Patient Management – Register patients with demographics and contact details.

Room Management – Track availability, type (ICU, General, Private), and status.

Appointment Management – Schedule, reschedule, or cancel doctor-patient appointments.

Medicine Inventory – Store medicine stock, expiry dates, and prices.

Prescription Management – Create prescriptions issued by doctors.

Prescription Items – Add medicines prescribed in each prescription.

# Tech Stack

Language: Python 3.x

Database: MySQL

Libraries:

mysql-connector-python – MySQL connectivity

tabulate – (optional) for clean tabular outputs in CLI

datetime – handle appointment and prescription dates

# Installation & Setup
1. Clone the Repository
git clone https://github.com/yourusername/hospital-management-system.git
cd hospital-management-system

2. Setup MySQL Database
CREATE DATABASE hospital_db;
USE hospital_db;
-- Run schema.sql file to create all required tables
SOURCE schema.sql;

3. Configure Database Connection

Update config.py with your MySQL credentials:

DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "yourpassword"
DB_NAME = "hospital_db"

4. Install Dependencies
pip install mysql-connector-python tabulate

5. Run the Application
python main.py

# Database Schema
ER Diagram (ASCII Representation)
+-------------+       +-----------+        +--------------+
| Department  |1-----<|  Doctor   |        |   Patient    |
+-------------+       +-----------+        +--------------+
                         | 1                  |
                         |                    |
                         v                    v
                     +-----------+        +-----------+
                     |Appointment|>------<|  Room     |
                     +-----------+        +-----------+
                          |
                          v
                     +-----------+      +-------------------+
                     |Prescription|1---<|Prescription_Items |
                     +-----------+      +-------------------+
                          |
                          v
                     +-----------+
                     | Medicine  |
                     +-----------+

-Example Tables
--Departments
--Doctors
--Patients
--Rooms
--Appointments
--Medicines
--Prescriptions
--Prescription_Items

# Future Enhancements
-User Authentication – Roles: Admin, Doctor, Receptionist, Pharmacist
-Billing System – Generate bills from medicines, room charges, and appointments
-Reports – Analytics on patient count, revenue, and medicine usage
-Search & Filters – Search patients, doctors, and available rooms
-Validation – Prevent appointment clashes, auto-update room occupancy
-Backup – Export/import data to CSV/Excel
-GUI / Web App – Upgrade to Tkinter, PyQt, Flask, or Django

# Contributing
Contributions are welcome!
-Fork the repository
-Create your feature branch (git checkout -b feature/new-feature)
-Commit changes (git commit -m "Add new feature")
-Push to the branch (git push origin feature/new-feature)
-Open a Pull Request
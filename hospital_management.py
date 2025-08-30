import mysql.connector
from datetime import datetime
pa = input('Enter your mysql password :---->   ')
# Database Connection
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password=pa,
        database="hospital_db"
    )

# DEPARTMENT CRUD OPERATIONS
def create_department():
    conn = connect_db()
    cursor = conn.cursor()
    print("\n--- CREATE NEW DEPARTMENT ---")
    name = input("Department Name: ").strip()
    head = input("Department Head: ").strip()
    
    cursor.execute("""
    INSERT INTO Departments (name, head)
    VALUES (%s, %s)
    """, (name, head))
    
    conn.commit()
    print(f"\n✅ Department '{name}' created successfully!")
    cursor.close()
    conn.close()

def view_departments():
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    print("\n--- ALL DEPARTMENTS ---")
    cursor.execute("SELECT * FROM Departments ORDER BY name")
    departments = cursor.fetchall()
    
    if not departments:
        print("No departments found!")
        return
    
    print("\nID | Department Name".ljust(30) + " | Head".ljust(25) + " | Created On")
    print("-"*80)
    for dept in departments:
        print(f"{dept['dept_id']}  | {dept['name'].ljust(25)} | {dept['head'].ljust(20)} | {dept['created_at'].strftime('%d/%m/%Y')}")

def update_department():
    view_departments()
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    dept_id = input("\nEnter Department ID to update: ")
    if not dept_id.isdigit():
        print("❌ Invalid department ID!")
        return
    
    cursor.execute("SELECT * FROM Departments WHERE dept_id = %s", (dept_id,))
    dept = cursor.fetchone()
    
    if not dept:
        print("❌ Department not found!")
        return
    
    print("\nCurrent Values:")
    print(f"1. Name: {dept['name']}")
    print(f"2. Head: {dept['head']}")
    
    choice = input("\nWhich field to update? (1/2): ")
    if choice == "1":
        new_value = input("Enter new department name: ").strip()
        if not new_value:
            print("❌ Name cannot be empty!")
            return
        cursor.execute("UPDATE Departments SET name = %s WHERE dept_id = %s", (new_value, dept_id))
    elif choice == "2":
        new_value = input("Enter new department head: ").strip()
        cursor.execute("UPDATE Departments SET head = %s WHERE dept_id = %s", (new_value, dept_id))
    else:
        print("❌ Invalid choice!")
        return
    
    conn.commit()
    print("✅ Department updated successfully!")
    cursor.close()
    conn.close()

def delete_department():
    view_departments()
    conn = connect_db()
    cursor = conn.cursor()
    
    dept_id = input("\nEnter Department ID to delete: ")
    if not dept_id.isdigit():
        print("❌ Invalid department ID!")
        return
    
    # Check if department exists
    cursor.execute("SELECT * FROM Departments WHERE dept_id = %s", (dept_id,))
    if not cursor.fetchone():
        print("❌ Department not found!")
        return
    
    confirm = input(f"Are you sure you want to delete department #{dept_id}? (y/n): ").lower()
    if confirm != 'y':
        print("Deletion cancelled!")
        return
    
    cursor.execute("DELETE FROM Departments WHERE dept_id = %s", (dept_id,))
    conn.commit()
    print("✅ Department deleted successfully!")
    cursor.close()
    conn.close()

# MENU SYSTEM
def dept_menu():
    while True:
        print("\nDEPARTMENT MANAGEMENT")
        print("1. Create Department")
        print("2. View All Departments")
        print("3. Update Department")
        print("4. Delete Department")
        print("5. Back to Main Menu")
        
        choice = input("Enter your choice (1-5): ")
        if choice == "1":
            create_department()
        elif choice == "2":
            view_departments()
        elif choice == "3":
            update_department()
        elif choice == "4":
            delete_department()
        elif choice == "5":
            break

# DOCTOR CRUD OPERATIONS
def create_doctor():
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    print("\n--- CREATE NEW DOCTOR ---")
    
    # First get all departments for selection
    cursor.execute("SELECT dept_id, name FROM Departments ORDER BY name")
    departments = cursor.fetchall()
    
    if not departments:
        print("❌ No departments found! Create departments first.")
        return
    
    print("\nAvailable Departments:")
    for dept in departments:
        print(f"{dept['dept_id']}: {dept['name']}")
    
    # Get doctor details
    first_name = input("First Name: ").strip()
    last_name = input("Last Name: ").strip()
    specialization = input("Specialization: ").strip()
    dept_id = input("Department ID: ").strip()
    
    # Validate inputs
    if not first_name or not last_name:
        print("❌ First and Last names are required!")
        return
        
    if not dept_id.isdigit() or not any(dept['dept_id'] == int(dept_id) for dept in departments):
        print("❌ Invalid department ID!")
        return
    
    cursor.execute("""
    INSERT INTO Doctors (first_name, last_name, specialization, dept_id)
    VALUES (%s, %s, %s, %s)
    """, (first_name, last_name, specialization, dept_id))
    
    conn.commit()
    print(f"\n✅ Dr. {first_name} {last_name} added successfully!")
    cursor.close()
    conn.close()

def view_doctors():
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("""
    SELECT d.doctor_id, d.first_name, d.last_name, d.specialization, 
           dept.name as department, dept.dept_id
    FROM Doctors d
    JOIN Departments dept ON d.dept_id = dept.dept_id
    ORDER BY d.last_name, d.first_name
    """)
    doctors = cursor.fetchall()
    
    print("\n--- ALL DOCTORS ---")
    if not doctors:
        print("No doctors found!")
        return
    
    print("\nID | Doctor Name".ljust(25) + " | Specialization".ljust(25) + " | Department")
    print("-"*80)
    for doc in doctors:
        print(f"{doc['doctor_id']}  | Dr. {doc['first_name']} {doc['last_name'].ljust(15)} | {doc['specialization'].ljust(20)} | {doc['department']}")

def update_doctor():
    view_doctors()
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    doctor_id = input("\nEnter Doctor ID to update: ")
    if not doctor_id.isdigit():
        print("❌ Invalid doctor ID!")
        return
    
    # Get current doctor data
    cursor.execute("""
    SELECT d.*, dept.name as dept_name 
    FROM Doctors d
    JOIN Departments dept ON d.dept_id = dept.dept_id
    WHERE d.doctor_id = %s
    """, (doctor_id,))
    doctor = cursor.fetchone()
    
    if not doctor:
        print("❌ Doctor not found!")
        return
    
    # Get available departments
    cursor.execute("SELECT dept_id, name FROM Departments ORDER BY name")
    departments = cursor.fetchall()
    
    print("\nCurrent Doctor Details:")
    print(f"1. First Name: {doctor['first_name']}")
    print(f"2. Last Name: {doctor['last_name']}")
    print(f"3. Specialization: {doctor['specialization']}")
    print(f"4. Department: {doctor['dept_name']} (ID: {doctor['dept_id']})")
    
    field = input("\nWhich field to update? (1-4): ")
    
    if field == "1":
        new_value = input("Enter new first name: ").strip()
        if not new_value:
            print("❌ First name cannot be empty!")
            return
        cursor.execute("UPDATE Doctors SET first_name = %s WHERE doctor_id = %s", 
                      (new_value, doctor_id))
    elif field == "2":
        new_value = input("Enter new last name: ").strip()
        if not new_value:
            print("❌ Last name cannot be empty!")
            return
        cursor.execute("UPDATE Doctors SET last_name = %s WHERE doctor_id = %s", 
                      (new_value, doctor_id))
    elif field == "3":
        new_value = input("Enter new specialization: ").strip()
        cursor.execute("UPDATE Doctors SET specialization = %s WHERE doctor_id = %s", 
                      (new_value, doctor_id))
    elif field == "4":
        print("\nAvailable Departments:")
        for dept in departments:
            print(f"{dept['dept_id']}: {dept['name']}")
        new_value = input("Enter new department ID: ").strip()
        if not new_value.isdigit() or not any(dept['dept_id'] == int(new_value) for dept in departments):
            print("❌ Invalid department ID!")
            return
        cursor.execute("UPDATE Doctors SET dept_id = %s WHERE doctor_id = %s", 
                      (new_value, doctor_id))
    else:
        print("❌ Invalid choice!")
        return
    
    conn.commit()
    print("✅ Doctor updated successfully!")
    cursor.close()
    conn.close()

def delete_doctor():
    view_doctors()
    conn = connect_db()
    cursor = conn.cursor()
    
    doctor_id = input("\nEnter Doctor ID to delete: ")
    if not doctor_id.isdigit():
        print("❌ Invalid doctor ID!")
        return
    
    # Check if doctor exists
    cursor.execute("SELECT * FROM Doctors WHERE doctor_id = %s", (doctor_id,))
    if not cursor.fetchone():
        print("❌ Doctor not found!")
        return
    
    confirm = input(f"Are you sure you want to delete doctor #{doctor_id}? (y/n): ").lower()
    if confirm != 'y':
        print("Deletion cancelled!")
        return
    
    cursor.execute("DELETE FROM Doctors WHERE doctor_id = %s", (doctor_id,))
    conn.commit()
    print("✅ Doctor deleted successfully!")
    cursor.close()
    conn.close()

# MENU SYSTEM
def doctor_menu():
    while True:
        print("\nDOCTOR MANAGEMENT")
        print("1. Create Doctor")
        print("2. View All Doctors")
        print("3. Update Doctor")
        print("4. Delete Doctor")
        print("5. Back to Main Menu")
        
        choice = input("Enter your choice (1-5): ")
        if choice == "1":
            create_doctor()
        elif choice == "2":
            view_doctors()
        elif choice == "3":
            update_doctor()
        elif choice == "4":
            delete_doctor()
        elif choice == "5":
            break
        else:
            print("❌ Invalid choice! Please try again.")

# PATIENT CRUD OPERATIONS
def create_patient():
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    print("\n--- REGISTER NEW PATIENT ---")
    
    # Get patient details
    first_name = input("First Name: ").strip()
    last_name = input("Last Name: ").strip()
    dob = input("Date of Birth (YYYY-MM-DD): ").strip()
    phone = input("Phone Number: ").strip()
    
    # Validate inputs
    if not first_name or not last_name:
        print("❌ First and Last names are required!")
        return
    
    try:
        datetime.strptime(dob, '%Y-%m-%d') if dob else None
    except ValueError:
        print("❌ Invalid date format! Use YYYY-MM-DD")
        return
    
    cursor.execute("""
    INSERT INTO Patients (first_name, last_name, dob, phone)
    VALUES (%s, %s, %s, %s)
    """, (
        first_name, 
        last_name, 
        dob if dob else None, 
        phone if phone else None
    ))
    
    conn.commit()
    print(f"\n✅ Patient {first_name} {last_name} registered successfully!")
    cursor.close()
    conn.close()

def view_patients(show_header=True):
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("""
    SELECT 
        patient_id,
        first_name,
        last_name,
        dob,
        phone,
        admitted_at
    FROM Patients
    ORDER BY last_name, first_name
    """)
    
    patients = cursor.fetchall()
    
    if show_header:
        print("\n--- ALL PATIENTS ---")
    
    if not patients:
        print("No patients found!")
        return
    
    print("\nID | Patient Name".ljust(25) + " | Date of Birth".ljust(15) + " | Phone".ljust(15) + " | Admission Date")
    print("-"*80)
    for patient in patients:
        dob = patient['dob'].strftime('%d/%m/%Y') if patient['dob'] else 'N/A'
        admitted = patient['admitted_at'].strftime('%d/%m/%Y %H:%M')
        print(
            f"{patient['patient_id']}  | "
            f"{patient['first_name']} {patient['last_name'].ljust(15)} | "
            f"{dob.ljust(15)} | "
            f"{patient['phone'].ljust(15) if patient['phone'] else 'N/A'.ljust(15)} | "
            f"{admitted}"
        )

def update_patient():
    view_patients()
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    patient_id = input("\nEnter Patient ID to update: ")
    if not patient_id.isdigit():
        print("❌ Invalid patient ID!")
        return
    
    # Get current patient data
    cursor.execute("SELECT * FROM Patients WHERE patient_id = %s", (patient_id,))
    patient = cursor.fetchone()
    
    if not patient:
        print("❌ Patient not found!")
        return
    
    print("\nCurrent Patient Details:")
    print(f"1. First Name: {patient['first_name']}")
    print(f"2. Last Name: {patient['last_name']}")
    print(f"3. Date of Birth: {patient['dob'] if patient['dob'] else 'N/A'}")
    print(f"4. Phone: {patient['phone'] if patient['phone'] else 'N/A'}")
    
    field = input("\nWhich field to update? (1-4): ")
    
    if field == "1":
        new_value = input("Enter new first name: ").strip()
        if not new_value:
            print("❌ First name cannot be empty!")
            return
        cursor.execute("UPDATE Patients SET first_name = %s WHERE patient_id = %s", 
                      (new_value, patient_id))
    elif field == "2":
        new_value = input("Enter new last name: ").strip()
        if not new_value:
            print("❌ Last name cannot be empty!")
            return
        cursor.execute("UPDATE Patients SET last_name = %s WHERE patient_id = %s", 
                      (new_value, patient_id))
    elif field == "3":
        new_value = input("Enter new date of birth (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(new_value, '%Y-%m-%d') if new_value else None
        except ValueError:
            print("❌ Invalid date format! Use YYYY-MM-DD")
            return
        cursor.execute("UPDATE Patients SET dob = %s WHERE patient_id = %s", 
                      (new_value if new_value else None, patient_id))
    elif field == "4":
        new_value = input("Enter new phone number: ").strip()
        cursor.execute("UPDATE Patients SET phone = %s WHERE patient_id = %s", 
                      (new_value if new_value else None, patient_id))
    else:
        print("❌ Invalid choice!")
        return
    
    conn.commit()
    print("✅ Patient updated successfully!")
    cursor.close()
    conn.close()

def delete_patient():
    view_patients()
    conn = connect_db()
    cursor = conn.cursor()
    
    patient_id = input("\nEnter Patient ID to delete: ")
    if not patient_id.isdigit():
        print("❌ Invalid patient ID!")
        return
    
    # Check if patient exists
    cursor.execute("SELECT * FROM Patients WHERE patient_id = %s", (patient_id,))
    if not cursor.fetchone():
        print("❌ Patient not found!")
        return
    
    confirm = input(f"Are you sure you want to delete patient #{patient_id}? (y/n): ").lower()
    if confirm != 'y':
        print("Deletion cancelled!")
        return
    
    cursor.execute("DELETE FROM Patients WHERE patient_id = %s", (patient_id,))
    conn.commit()
    print("✅ Patient deleted successfully!")
    cursor.close()
    conn.close()

# MENU SYSTEM
def patient_menu():
    while True:
        print("\nPATIENT MANAGEMENT")
        print("1. Register New Patient")
        print("2. View All Patients")
        print("3. Update Patient")
        print("4. Delete Patient")
        print("5. Back to Main Menu")
        
        choice = input("Enter your choice (1-5): ")
        if choice == "1":
            create_patient()
        elif choice == "2":
            view_patients()
        elif choice == "3":
            update_patient()
        elif choice == "4":
            delete_patient()
        elif choice == "5":
            break
        else:
            print("❌ Invalid choice! Please try again.")

# ROOM CRUD OPERATIONS
def create_room():
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    print("\n--- ADD NEW ROOM ---")
    
    room_number = input("Room Number (e.g. 101A): ").strip()
    
    print("\nRoom Types:")
    print("1. General")
    print("2. ICU")
    print("3. Private")
    room_type = input("Select room type (1-3): ")
    
    # Validate inputs
    if not room_number:
        print("❌ Room number is required!")
        return
    
    room_types = {1: 'General', 2: 'ICU', 3: 'Private'}
    selected_type = room_types.get(int(room_type), 'General') if room_type.isdigit() else None
    
    if not selected_type:
        print("❌ Invalid room type selection!")
        return
    
    cursor.execute("""
    INSERT INTO Rooms (room_number, room_type)
    VALUES (%s, %s)
    """, (room_number, selected_type))
    
    conn.commit()
    print(f"\n✅ Room {room_number} added successfully!")
    cursor.close()
    conn.close()

def view_rooms(show_header=True):
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("""
    SELECT 
        room_id,
        room_number,
        room_type,
        status
    FROM Rooms
    ORDER BY room_number
    """)
    
    rooms = cursor.fetchall()
    
    if show_header:
        print("\n--- ALL ROOMS ---")
    
    if not rooms:
        print("No rooms found!")
        return
    
    print("\nID | Room Number".ljust(15) + " | Type".ljust(10) + " | Status")
    print("-"*50)
    for room in rooms:
        print(
            f"{room['room_id']}  | "
            f"{room['room_number'].ljust(12)} | "
            f"{room['room_type'].ljust(8)} | "
            f"{room['status']}"
        )

def update_room():
    view_rooms()
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    room_id = input("\nEnter Room ID to update: ")
    if not room_id.isdigit():
        print("❌ Invalid room ID!")
        return
    
    # Get current room data
    cursor.execute("SELECT * FROM Rooms WHERE room_id = %s", (room_id,))
    room = cursor.fetchone()
    
    if not room:
        print("❌ Room not found!")
        return
    
    print("\nCurrent Room Details:")
    print(f"1. Room Number: {room['room_number']}")
    print(f"2. Room Type: {room['room_type']}")
    print(f"3. Status: {room['status']}")
    
    field = input("\nWhich field to update? (1-3): ")
    
    if field == "1":
        new_value = input("Enter new room number: ").strip()
        if not new_value:
            print("❌ Room number cannot be empty!")
            return
        cursor.execute("UPDATE Rooms SET room_number = %s WHERE room_id = %s", 
                      (new_value, room_id))
    elif field == "2":
        print("\nRoom Types:")
        print("1. General")
        print("2. ICU")
        print("3. Private")
        new_value = input("Select new room type (1-3): ")
        room_types = {1: 'General', 2: 'ICU', 3: 'Private'}
        selected_type = room_types.get(int(new_value), None) if new_value.isdigit() else None
        
        if not selected_type:
            print("❌ Invalid room type selection!")
            return
        cursor.execute("UPDATE Rooms SET room_type = %s WHERE room_id = %s", 
                      (selected_type, room_id))
    elif field == "3":
        print("\nRoom Status:")
        print("1. Available")
        print("2. Occupied")
        new_value = input("Select new status (1-2): ")
        status_types = {1: 'Available', 2: 'Occupied'}
        selected_status = status_types.get(int(new_value), None) if new_value.isdigit() else None
        
        if not selected_status:
            print("❌ Invalid status selection!")
            return
        cursor.execute("UPDATE Rooms SET status = %s WHERE room_id = %s", 
                      (selected_status, room_id))
    else:
        print("❌ Invalid choice!")
        return
    
    conn.commit()
    print("✅ Room updated successfully!")
    cursor.close()
    conn.close()

def delete_room():
    view_rooms()
    conn = connect_db()
    cursor = conn.cursor()
    
    room_id = input("\nEnter Room ID to delete: ")
    if not room_id.isdigit():
        print("❌ Invalid room ID!")
        return
    
    # Check if room exists
    cursor.execute("SELECT * FROM Rooms WHERE room_id = %s", (room_id,))
    if not cursor.fetchone():
        print("❌ Room not found!")
        return
    
    confirm = input(f"Are you sure you want to delete room #{room_id}? (y/n): ").lower()
    if confirm != 'y':
        print("Deletion cancelled!")
        return
    
    cursor.execute("DELETE FROM Rooms WHERE room_id = %s", (room_id,))
    conn.commit()
    print("✅ Room deleted successfully!")
    cursor.close()
    conn.close()

# MENU SYSTEM
def room_menu():
    while True:
        print("\nROOM MANAGEMENT")
        print("1. Add New Room")
        print("2. View All Rooms")
        print("3. Update Room")
        print("4. Delete Room")
        print("5. Back to Main Menu")
        
        choice = input("Enter your choice (1-5): ")
        if choice == "1":
            create_room()
        elif choice == "2":
            view_rooms()
        elif choice == "3":
            update_room()
        elif choice == "4":
            delete_room()
        elif choice == "5":
            break
        else:
            print("❌ Invalid choice! Please try again.")

# APPOINTMENT CRUD OPERATIONS
def create_appointment():
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    print("\n--- CREATE NEW APPOINTMENT ---")
    
    # Get available patients
    cursor.execute("SELECT patient_id, first_name, last_name FROM Patients ORDER BY last_name")
    patients = cursor.fetchall()
    
    if not patients:
        print("❌ No patients found! Register patients first.")
        return
    
    print("\nAvailable Patients:")
    for patient in patients:
        print(f"{patient['patient_id']}: {patient['first_name']} {patient['last_name']}")
    
    # Get available doctors
    cursor.execute("SELECT doctor_id, first_name, last_name, specialization FROM Doctors ORDER BY last_name")
    doctors = cursor.fetchall()
    
    if not doctors:
        print("❌ No doctors found! Add doctors first.")
        return
    
    print("\nAvailable Doctors:")
    for doctor in doctors:
        print(f"{doctor['doctor_id']}: Dr. {doctor['first_name']} {doctor['last_name']} ({doctor['specialization']})")
    
    # Get appointment details
    patient_id = input("\nEnter Patient ID: ").strip()
    doctor_id = input("Enter Doctor ID: ").strip()
    app_date = input("Appointment Date & Time (YYYY-MM-DD HH:MM): ").strip()
    
    # Validate inputs
    if not patient_id.isdigit() or not any(p['patient_id'] == int(patient_id) for p in patients):
        print("❌ Invalid patient ID!")
        return
    
    if not doctor_id.isdigit() or not any(d['doctor_id'] == int(doctor_id) for d in doctors):
        print("❌ Invalid doctor ID!")
        return
    
    try:
        datetime.strptime(app_date, '%Y-%m-%d %H:%M')
    except ValueError:
        print("❌ Invalid datetime format! Use YYYY-MM-DD HH:MM")
        return
    
    # Get status if needed (default to Scheduled)
    status = 'Scheduled'
    
    cursor.execute("""
    INSERT INTO Appointments (patient_id, doctor_id, app_date, status)
    VALUES (%s, %s, %s, %s)
    """, (patient_id, doctor_id, app_date, status))
    
    conn.commit()
    print("\n✅ Appointment created successfully!")
    cursor.close()
    conn.close()

def view_appointments(show_header=True):
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("""
    SELECT 
        a.app_id,
        p.first_name AS patient_fname,
        p.last_name AS patient_lname,
        d.first_name AS doctor_fname,
        d.last_name AS doctor_lname,
        d.specialization,
        a.app_date,
        a.status
    FROM Appointments a
    JOIN Patients p ON a.patient_id = p.patient_id
    JOIN Doctors d ON a.doctor_id = d.doctor_id
    ORDER BY a.app_date DESC
    """)
    
    appointments = cursor.fetchall()
    
    if show_header:
        print("\n--- ALL APPOINTMENTS ---")
    
    if not appointments:
        print("No appointments found!")
        return
    
    print("\nID | Patient".ljust(25) + " | Doctor".ljust(25) + " | Date & Time".ljust(20) + " | Status")
    print("-"*90)
    for app in appointments:
        app_time = app['app_date'].strftime('%d/%m/%Y %H:%M')
        print(
            f"{app['app_id']}  | "
            f"{app['patient_fname']} {app['patient_lname'].ljust(15)} | "
            f"Dr. {app['doctor_fname']} {app['doctor_lname'].ljust(15)} | "
            f"{app_time.ljust(18)} | "
            f"{app['status']}"
        )

def update_appointment():
    view_appointments()
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    app_id = input("\nEnter Appointment ID to update: ").strip()
    if not app_id.isdigit():
        print("❌ Invalid appointment ID!")
        return
    
    # Get current appointment data
    cursor.execute("""
    SELECT a.*, 
           p.first_name AS patient_fname, 
           p.last_name AS patient_lname,
           d.first_name AS doctor_fname,
           d.last_name AS doctor_lname
    FROM Appointments a
    JOIN Patients p ON a.patient_id = p.patient_id
    JOIN Doctors d ON a.doctor_id = d.doctor_id
    WHERE a.app_id = %s
    """, (app_id,))
    
    appointment = cursor.fetchone()
    
    if not appointment:
        print("❌ Appointment not found!")
        return
    
    print("\nCurrent Appointment Details:")
    print(f"Patient: {appointment['patient_fname']} {appointment['patient_lname']}")
    print(f"Doctor: Dr. {appointment['doctor_fname']} {appointment['doctor_lname']}")
    print(f"1. Date & Time: {appointment['app_date'].strftime('%Y-%m-%d %H:%M')}")
    print(f"2. Status: {appointment['status']}")
    
    field = input("\nWhich field to update? (1-2): ")
    
    if field == "1":
        new_value = input("Enter new date & time (YYYY-MM-DD HH:MM): ").strip()
        try:
            datetime.strptime(new_value, '%Y-%m-%d %H:%M')
            cursor.execute("UPDATE Appointments SET app_date = %s WHERE app_id = %s", 
                          (new_value, app_id))
        except ValueError:
            print("❌ Invalid datetime format! Use YYYY-MM-DD HH:MM")
            return
    elif field == "2":
        print("\nStatus Options:")
        print("1. Scheduled")
        print("2. Completed")
        print("3. Cancelled")
        status_choice = input("Select status (1-3): ").strip()
        status_mapping = {'1': 'Scheduled', '2': 'Completed', '3': 'Cancelled'}
        
        if status_choice not in status_mapping:
            print("❌ Invalid status selection!")
            return
            
        cursor.execute("UPDATE Appointments SET status = %s WHERE app_id = %s", 
                      (status_mapping[status_choice], app_id))
    else:
        print("❌ Invalid choice!")
        return
    
    conn.commit()
    print("✅ Appointment updated successfully!")
    cursor.close()
    conn.close()

def delete_appointment():
    view_appointments()
    conn = connect_db()
    cursor = conn.cursor()
    
    app_id = input("\nEnter Appointment ID to delete: ").strip()
    if not app_id.isdigit():
        print("❌ Invalid appointment ID!")
        return
    
    # Check if appointment exists
    cursor.execute("SELECT * FROM Appointments WHERE app_id = %s", (app_id,))
    if not cursor.fetchone():
        print("❌ Appointment not found!")
        return
    
    confirm = input(f"Are you sure you want to delete appointment #{app_id}? (y/n): ").lower()
    if confirm != 'y':
        print("Deletion cancelled!")
        return
    
    cursor.execute("DELETE FROM Appointments WHERE app_id = %s", (app_id,))
    conn.commit()
    print("✅ Appointment deleted successfully!")
    cursor.close()
    conn.close()

# MENU SYSTEM
def appointment_menu():
    while True:
        print("\nAPPOINTMENT MANAGEMENT")
        print("1. Create Appointment")
        print("2. View Appointments")
        print("3. Update Appointment")
        print("4. Delete Appointment")
        print("5. Back to Main Menu")
        
        choice = input("Enter your choice (1-5): ")
        if choice == "1":
            create_appointment()
        elif choice == "2":
            view_appointments()
        elif choice == "3":
            update_appointment()
        elif choice == "4":
            delete_appointment()
        elif choice == "5":
            break
        else:
            print("❌ Invalid choice! Please try again.")

# MEDICINE CRUD OPERATIONS
def create_medicine():
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    print("\n--- ADD NEW MEDICINE ---")
    
    name = input("Medicine Name: ").strip()
    stock = input("Initial Stock (default 0): ").strip()
    price = input("Price per unit: ").strip()
    expiry_date = input("Expiry Date (YYYY-MM-DD): ").strip()
    
    # Validate inputs
    if not name:
        print("❌ Medicine name is required!")
        return
    
    try:
        stock = int(stock) if stock else 0
        price = float(price) if price else 0.0
    except ValueError:
        print("❌ Invalid number format!")
        return
    
    if expiry_date:
        try:
            datetime.strptime(expiry_date, '%Y-%m-%d')
        except ValueError:
            print("❌ Invalid date format! Use YYYY-MM-DD")
            return
    
    cursor.execute("""
    INSERT INTO Medicines (name, stock, price, expiry_date)
    VALUES (%s, %s, %s, %s)
    """, (name, stock, price, expiry_date if expiry_date else None))
    
    conn.commit()
    print(f"\n✅ Medicine '{name}' added successfully!")
    cursor.close()
    conn.close()

def view_medicines(show_header=True):
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("""
    SELECT 
        med_id,
        name,
        stock,
        price,
        expiry_date
    FROM Medicines
    ORDER BY name
    """)
    
    medicines = cursor.fetchall()
    
    if show_header:
        print("\n--- MEDICINE INVENTORY ---")
    
    if not medicines:
        print("No medicines found!")
        return
    
    print("\nID | Medicine Name".ljust(30) + " | Stock".ljust(10) + " | Price".ljust(15) + " | Expiry Date")
    print("-"*80)
    for med in medicines:
        expiry = med['expiry_date'].strftime('%d/%m/%Y') if med['expiry_date'] else 'N/A'
        print(
            f"{med['med_id']}  | "
            f"{med['name'].ljust(25)} | "
            f"{str(med['stock']).ljust(6)} | "
            f"₹{str(med['price']).ljust(12)} | "
            f"{expiry}"
        )

def update_medicine():
    view_medicines()
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    med_id = input("\nEnter Medicine ID to update: ").strip()
    if not med_id.isdigit():
        print("❌ Invalid medicine ID!")
        return
    
    # Get current medicine data
    cursor.execute("SELECT * FROM Medicines WHERE med_id = %s", (med_id,))
    medicine = cursor.fetchone()
    
    if not medicine:
        print("❌ Medicine not found!")
        return
    
    print("\nCurrent Medicine Details:")
    print(f"1. Name: {medicine['name']}")
    print(f"2. Stock: {medicine['stock']}")
    print(f"3. Price: ₹{medicine['price']}")
    print(f"4. Expiry Date: {medicine['expiry_date'] if medicine['expiry_date'] else 'N/A'}")
    
    field = input("\nWhich field to update? (1-4): ")
    
    if field == "1":
        new_value = input("Enter new medicine name: ").strip()
        if not new_value:
            print("❌ Medicine name cannot be empty!")
            return
        cursor.execute("UPDATE Medicines SET name = %s WHERE med_id = %s", 
                      (new_value, med_id))
    elif field == "2":
        new_value = input("Enter new stock quantity: ").strip()
        try:
            stock = int(new_value) if new_value else 0
            cursor.execute("UPDATE Medicines SET stock = %s WHERE med_id = %s", 
                          (stock, med_id))
        except ValueError:
            print("❌ Invalid stock quantity!")
            return
    elif field == "3":
        new_value = input("Enter new price: ").strip()
        try:
            price = float(new_value) if new_value else 0.0
            cursor.execute("UPDATE Medicines SET price = %s WHERE med_id = %s", 
                          (price, med_id))
        except ValueError:
            print("❌ Invalid price!")
            return
    elif field == "4":
        new_value = input("Enter new expiry date (YYYY-MM-DD): ").strip()
        try:
            if new_value:
                datetime.strptime(new_value, '%Y-%m-%d')
            cursor.execute("UPDATE Medicines SET expiry_date = %s WHERE med_id = %s", 
                          (new_value if new_value else None, med_id))
        except ValueError:
            print("❌ Invalid date format! Use YYYY-MM-DD")
            return
    else:
        print("❌ Invalid choice!")
        return
    
    conn.commit()
    print("✅ Medicine updated successfully!")
    cursor.close()
    conn.close()

def delete_medicine():
    view_medicines()
    conn = connect_db()
    cursor = conn.cursor()
    
    med_id = input("\nEnter Medicine ID to delete: ").strip()
    if not med_id.isdigit():
        print("❌ Invalid medicine ID!")
        return
    
    # Check if medicine exists
    cursor.execute("SELECT * FROM Medicines WHERE med_id = %s", (med_id,))
    if not cursor.fetchone():
        print("❌ Medicine not found!")
        return
    
    confirm = input(f"Are you sure you want to delete medicine #{med_id}? (y/n): ").lower()
    if confirm != 'y':
        print("Deletion cancelled!")
        return
    
    cursor.execute("DELETE FROM Medicines WHERE med_id = %s", (med_id,))
    conn.commit()
    print("✅ Medicine deleted successfully!")
    cursor.close()
    conn.close()

def low_stock_report():
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    threshold = input("\nEnter stock threshold (default 10): ").strip()
    threshold = int(threshold) if threshold.isdigit() else 10
    
    cursor.execute("""
    SELECT * FROM Medicines 
    WHERE stock < %s 
    ORDER BY stock ASC
    """, (threshold,))
    
    medicines = cursor.fetchall()
    
    print(f"\n--- LOW STOCK REPORT (Below {threshold}) ---")
    if not medicines:
        print(f"No medicines below stock threshold of {threshold}!")
        return
    
    print("\nID | Medicine Name".ljust(30) + " | Stock".ljust(10) + " | Price".ljust(15))
    print("-"*70)
    for med in medicines:
        print(
            f"{med['med_id']}  | "
            f"{med['name'].ljust(25)} | "
            f"{str(med['stock']).ljust(6)} | "
            f"₹{str(med['price']).ljust(12)}"
        )

# MENU SYSTEM
def medicine_menu():
    while True:
        print("\nMEDICINE MANAGEMENT")
        print("1. Add New Medicine")
        print("2. View All Medicines")
        print("3. Update Medicine")
        print("4. Delete Medicine")
        print("5. Low Stock Report")
        print("6. Back to Main Menu")
        
        choice = input("Enter your choice (1-6): ")
        if choice == "1":
            create_medicine()
        elif choice == "2":
            view_medicines()
        elif choice == "3":
            update_medicine()
        elif choice == "4":
            delete_medicine()
        elif choice == "5":
            low_stock_report()
        elif choice == "6":
            break
        else:
            print("❌ Invalid choice! Please try again.")

# PRESCRIPTION CRUD OPERATIONS
def create_prescription():
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    print("\n--- CREATE NEW PRESCRIPTION ---")
    
    # Get available patients
    cursor.execute("SELECT patient_id, first_name, last_name FROM Patients ORDER BY last_name")
    patients = cursor.fetchall()
    
    if not patients:
        print("❌ No patients found! Register patients first.")
        return
    
    print("\nAvailable Patients:")
    for patient in patients:
        print(f"{patient['patient_id']}: {patient['first_name']} {patient['last_name']}")
    
    # Get available doctors
    cursor.execute("SELECT doctor_id, first_name, last_name FROM Doctors ORDER BY last_name")
    doctors = cursor.fetchall()
    
    if not doctors:
        print("❌ No doctors found! Add doctors first.")
        return
    
    print("\nAvailable Doctors:")
    for doctor in doctors:
        print(f"{doctor['doctor_id']}: Dr. {doctor['first_name']} {doctor['last_name']}")
    
    # Get prescription details
    patient_id = input("\nSelect Patient ID: ").strip()
    doctor_id = input("Select Doctor ID: ").strip()
    diagnosis = input("Enter Diagnosis: ").strip()
    
    # Validate inputs
    if not patient_id.isdigit() or not any(p['patient_id'] == int(patient_id) for p in patients):
        print("❌ Invalid patient ID!")
        return
    
    if not doctor_id.isdigit() or not any(d['doctor_id'] == int(doctor_id) for d in doctors):
        print("❌ Invalid doctor ID!")
        return
    
    if not diagnosis:
        print("❌ Diagnosis cannot be empty!")
        return
    
    cursor.execute("""
    INSERT INTO Prescriptions (patient_id, doctor_id, diagnosis)
    VALUES (%s, %s, %s)
    """, (patient_id, doctor_id, diagnosis))
    conn.commit()
    
    # Get the newly created prescription ID
    pres_id = cursor.lastrowid
    
    print("\n✅ Prescription created successfully!")
    
    # Add prescription items
    add_prescription_items(conn, pres_id)
    
    cursor.close()
    conn.close()

def add_prescription_items(conn, pres_id):
    cursor = conn.cursor(dictionary=True)
    
    while True:
        print("\n--- ADD MEDICINE TO PRESCRIPTION ---")
        cursor.execute("SELECT med_id, name FROM Medicines ORDER BY name")
        medicines = cursor.fetchall()
        
        if not medicines:
            print("❌ No medicines available!")
            break
        
        print("\nAvailable Medicines:")
        for med in medicines:
            print(f"{med['med_id']}: {med['name']}")
        
        med_id = input("\nSelect Medicine ID (or 'done' to finish): ").strip()
        
        if med_id.lower() == 'done':
            break
            
        if not med_id.isdigit() or not any(m['med_id'] == int(med_id) for m in medicines):
            print("❌ Invalid medicine ID!")
            continue
            
        dosage = input("Dosage (e.g., 500mg): ").strip()
        if not dosage:
            print("❌ Dosage is required!")
            continue
            
        duration = input("Duration (e.g., 1 week): ").strip()
        if not duration:
            print("❌ Duration is required!")
            continue
            
        cursor.execute("""
        INSERT INTO Prescription_Items (pres_id, med_id, dosage, duration)
        VALUES (%s, %s, %s, %s)
        """, (pres_id, med_id, dosage, duration))
        conn.commit()
        
        print("✅ Medicine added to prescription!")
    
    cursor.close()

def view_prescriptions(show_header=True):
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("""
    SELECT 
        p.pres_id,
        pt.first_name AS patient_fname,
        pt.last_name AS patient_lname,
        d.first_name AS doctor_fname,
        d.last_name AS doctor_lname,
        p.diagnosis,
        p.created_at,
        COUNT(pi.item_id) AS items_count
    FROM Prescriptions p
    JOIN Patients pt ON p.patient_id = pt.patient_id
    JOIN Doctors d ON p.doctor_id = d.doctor_id
    LEFT JOIN Prescription_Items pi ON p.pres_id = pi.pres_id
    GROUP BY p.pres_id
    ORDER BY p.created_at DESC
    """)
    
    prescriptions = cursor.fetchall()
    
    if show_header:
        print("\n--- ALL PRESCRIPTIONS ---")
    
    if not prescriptions:
        print("No prescriptions found!")
        return
    
    print("\nID | Patient".ljust(25) + " | Doctor".ljust(25) + " | Diagnosis".ljust(30) + " | Date".ljust(15) + " | Items")
    print("-"*120)
    for pres in prescriptions:
        pres_date = pres['created_at'].strftime('%d/%m/%Y')
        print(
            f"{pres['pres_id']}  | "
            f"{pres['patient_fname']} {pres['patient_lname'].ljust(15)} | "
            f"Dr. {pres['doctor_fname']} {pres['doctor_lname'].ljust(15)} | "
            f"{pres['diagnosis'][:27].ljust(27)}... | "
            f"{pres_date.ljust(10)} | "
            f"{pres['items_count']}"
        )

def view_prescription_details(pres_id):
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    # Get prescription header
    cursor.execute("""
    SELECT 
        p.*,
        pt.first_name AS patient_fname,
        pt.last_name AS patient_lname,
        d.first_name AS doctor_fname,
        d.last_name AS doctor_lname
    FROM Prescriptions p
    JOIN Patients pt ON p.patient_id = pt.patient_id
    JOIN Doctors d ON p.doctor_id = d.doctor_id
    WHERE p.pres_id = %s
    """, (pres_id,))
    
    prescription = cursor.fetchone()
    
    if not prescription:
        print("❌ Prescription not found!")
        return
    
    print("\n--- PRESCRIPTION DETAILS ---")
    print(f"Prescription ID: {prescription['pres_id']}")
    print(f"Date: {prescription['created_at'].strftime('%d/%m/%Y %H:%M')}")
    print(f"Patient: {prescription['patient_fname']} {prescription['patient_lname']}")
    print(f"Doctor: Dr. {prescription['doctor_fname']} {prescription['doctor_lname']}")
    print(f"\nDiagnosis: {prescription['diagnosis']}")
    
    # Get prescription items
    cursor.execute("""
    SELECT 
        pi.item_id,
        m.name AS medicine_name,
        pi.dosage,
        pi.duration
    FROM Prescription_Items pi
    JOIN Medicines m ON pi.med_id = m.med_id
    WHERE pi.pres_id = %s
    """, (pres_id,))
    
    items = cursor.fetchall()
    
    print("\nPrescribed Medicines:")
    if not items:
        print("No medicines prescribed")
    else:
        print("\nID | Medicine".ljust(25) + " | Dosage".ljust(15) + " | Duration")
        print("-"*60)
        for item in items:
            print(
                f"{item['item_id']}  | "
                f"{item['medicine_name'].ljust(20)} | "
                f"{item['dosage'].ljust(12)} | "
                f"{item['duration']}"
            )
    
    cursor.close()
    conn.close()

def delete_prescription():
    view_prescriptions()
    conn = connect_db()
    cursor = conn.cursor()
    
    pres_id = input("\nEnter Prescription ID to delete: ").strip()
    if not pres_id.isdigit():
        print("❌ Invalid prescription ID!")
        return
    
    # Check if prescription exists
    cursor.execute("SELECT * FROM Prescriptions WHERE pres_id = %s", (pres_id,))
    if not cursor.fetchone():
        print("❌ Prescription not found!")
        return
    
    confirm = input(f"Are you sure you want to delete prescription #{pres_id}? (y/n): ").lower()
    if confirm != 'y':
        print("Deletion cancelled!")
        return
    
    # First delete prescription items
    cursor.execute("DELETE FROM Prescription_Items WHERE pres_id = %s", (pres_id,))
    # Then delete prescription
    cursor.execute("DELETE FROM Prescriptions WHERE pres_id = %s", (pres_id,))
    conn.commit()
    print("✅ Prescription deleted successfully!")
    cursor.close()
    conn.close()

# MENU SYSTEM
def prescription_menu():
    while True:
        print("\nPRESCRIPTION MANAGEMENT")
        print("1. Create New Prescription")
        print("2. View All Prescriptions")
        print("3. View Prescription Details")
        print("4. Delete Prescription")
        print("5. Back to Main Menu")
        
        choice = input("Enter your choice (1-5): ")
        if choice == "1":
            create_prescription()
        elif choice == "2":
            view_prescriptions()
        elif choice == "3":
            pres_id = input("Enter Prescription ID to view details: ").strip()
            view_prescription_details(pres_id)
        elif choice == "4":
            delete_prescription()
        elif choice == "5":
            break
        else:
            print("❌ Invalid choice! Please try again.")

# COMPLETE PRESCRIPTION ITEMS MANAGEMENT SYSTEM
def prescription_items_menu():
    while True:
        print("\nPRESCRIPTION ITEMS MANAGEMENT")
        print("1. Add Medicine to Prescription")
        print("2. View Prescription Items")
        print("3. Update Prescription Item")
        print("4. Remove Medicine from Prescription") 
        print("5. Back to Main Menu")
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == "1":
            add_medicine_to_prescription()
        elif choice == "2":
            view_prescription_items_menu()
        elif choice == "3":
            update_prescription_item()
        elif choice == "4":
            remove_prescription_item()
        elif choice == "5":
            break
        else:
            print("❌ Invalid choice! Please try again.")

def add_medicine_to_prescription():
    """Add new medicine to a prescription"""
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    try:
        # Show available prescriptions
        cursor.execute("""
        SELECT p.pres_id, CONCAT(pt.first_name, ' ', pt.last_name) as patient_name,
               CONCAT(d.first_name, ' ', d.last_name) as doctor_name, p.created_at
        FROM Prescriptions p
        JOIN Patients pt ON p.patient_id = pt.patient_id
        JOIN Doctors d ON p.doctor_id = d.doctor_id
        ORDER BY p.created_at DESC
        """)
        prescriptions = cursor.fetchall()
        
        if not prescriptions:
            print("❌ No prescriptions found! Create prescriptions first.")
            return
        
        print("\nAvailable Prescriptions:")
        for p in prescriptions:
            date_str = p['created_at'].strftime('%Y-%m-%d')
            print(f"ID: {p['pres_id']} | Patient: {p['patient_name']} | Doctor: Dr. {p['doctor_name']} | Date: {date_str}")
        
        # Get prescription selection
        pres_id = input("\nEnter Prescription ID to add medicine: ").strip()
        if not pres_id.isdigit() or not any(p['pres_id'] == int(pres_id) for p in prescriptions):
            print("❌ Invalid prescription ID!")
            return
        
        # Show available medicines with stock
        cursor.execute("""
        SELECT med_id, name, stock, price 
        FROM Medicines 
        WHERE stock > 0
        ORDER BY name
        """)
        medicines = cursor.fetchall()
        
        if not medicines:
            print("❌ No medicines available in stock!")
            return
        
        print("\nAvailable Medicines:")
        print("ID | Medicine Name".ljust(30) + " | Stock | Price")
        print("-"*50)
        for med in medicines:
            print(f"{med['med_id']}  | {med['name'].ljust(25)} | {str(med['stock']).ljust(5)} | ₹{med['price']}")
        
        # Get medicine selection and details
        med_id = input("\nEnter Medicine ID: ").strip()
        if not med_id.isdigit() or not any(m['med_id'] == int(med_id) for m in medicines):
            print("❌ Invalid medicine ID!")
            return
        
        dosage = input("Enter dosage (e.g., '500mg twice daily'): ").strip()
        duration = input("Enter duration (e.g., '7 days'): ").strip()
        
        if not dosage or not duration:
            print("❌ Dosage and duration are required!")
            return
        
        # Add to prescription
        cursor.execute("""
        INSERT INTO Prescription_Items (pres_id, med_id, dosage, duration)
        VALUES (%s, %s, %s, %s)
        """, (pres_id, med_id, dosage, duration))
        
        # Update medicine stock
        cursor.execute("UPDATE Medicines SET stock = stock - 1 WHERE med_id = %s", (med_id,))
        
        conn.commit()
        print(f"\n✅ Medicine added to prescription {pres_id} successfully!")
        
    except mysql.connector.Error as err:
        conn.rollback()
        print(f"❌ Database error: {err}")
    except Exception as e:
        conn.rollback()
        print(f"❌ Error: {str(e)}")
    finally:
        cursor.close()
        conn.close()

def view_prescription_items_menu():
    """View menu for prescription items (all or filtered)"""
    print("\nVIEW PRESCRIPTION ITEMS")
    print("1. View All Prescription Items")
    print("2. View Items for Specific Prescription")
    print("3. Back to Previous Menu")
    
    choice = input("Enter your choice (1-3): ")
    
    if choice == "1":
        view_prescription_items()
    elif choice == "2":
        pres_id = input("Enter Prescription ID: ").strip()
        if pres_id.isdigit():
            view_prescription_items(pres_id)
    elif choice == "3":
        return
    else:
        print("❌ Invalid choice!")

def view_prescription_items(pres_id=None):
    """View prescription items (all or for specific prescription)"""
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    try:
        if pres_id:
            # View items for specific prescription
            cursor.execute("""
            SELECT p.pres_id, CONCAT(pt.first_name, ' ', pt.last_name) as patient_name,
                   CONCAT(d.first_name, ' ', d.last_name) as doctor_name, p.diagnosis
            FROM Prescriptions p
            JOIN Patients pt ON p.patient_id = pt.patient_id
            JOIN Doctors d ON p.doctor_id = d.doctor_id
            WHERE p.pres_id = %s
            """, (pres_id,))
            
            prescription = cursor.fetchone()
            if not prescription:
                print(f"❌ Prescription {pres_id} not found!")
                return
            
            print(f"\nPRESCRIPTION #{prescription['pres_id']}")
            print(f"Patient: {prescription['patient_name']}")
            print(f"Doctor: Dr. {prescription['doctor_name']}")
            print(f"Diagnosis: {prescription['diagnosis']}")
            
            cursor.execute("""
            SELECT pi.item_id, m.name as medicine, pi.dosage, pi.duration
            FROM Prescription_Items pi
            JOIN Medicines m ON pi.med_id = m.med_id
            WHERE pi.pres_id = %s
            ORDER BY pi.item_id
            """, (pres_id,))
        else:
            # View all prescription items
            cursor.execute("""
            SELECT pi.item_id, pi.pres_id, 
                   CONCAT(pt.first_name, ' ', pt.last_name) as patient_name,
                   m.name as medicine, pi.dosage, pi.duration
            FROM Prescription_Items pi
            JOIN Prescriptions p ON pi.pres_id = p.pres_id
            JOIN Patients pt ON p.patient_id = pt.patient_id
            JOIN Medicines m ON pi.med_id = m.med_id
            ORDER BY pi.pres_id DESC, pi.item_id
            """)
        
        items = cursor.fetchall()
        if not items:
            print("\nNo prescription items found")
            return
        
        if pres_id:
            print("\nPRESCRIBED MEDICINES:")
            for item in items:
                print(f"\nID: {item['item_id']} - {item['medicine']}")
                print(f"Dosage: {item['dosage']}")
                print(f"Duration: {item['duration']}")
        else:
            current_pres = None
            print("\nALL PRESCRIPTION ITEMS:")
            print("-" * 90)
            for item in items:
                if item['pres_id'] != current_pres:
                    current_pres = item['pres_id']
                    print(f"\nPRESCRIPTION #{item['pres_id']} - Patient: {item['patient_name']}")
                    print("-" * 40)
                print(f"  {item['item_id']} | {item['medicine'].ljust(25)} | {item['dosage'].ljust(20)} | {item['duration']}")
    
    except mysql.connector.Error as err:
        print(f"❌ Database error: {err}")
    except Exception as e:
        print(f"❌ Error: {str(e)}")
    finally:
        cursor.close()
        conn.close()

def update_prescription_item():
    """Update dosage or duration of a prescription item"""
    view_prescription_items()
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    try:
        item_id = input("\nEnter Item ID to update: ").strip()
        if not item_id.isdigit():
            print("❌ Invalid item ID!")
            return
        
        # Get current item details
        cursor.execute("""
        SELECT pi.*, m.name as medicine_name
        FROM Prescription_Items pi
        JOIN Medicines m ON pi.med_id = m.med_id
        WHERE pi.item_id = %s
        """, (item_id,))
        
        item = cursor.fetchone()
        if not item:
            print("❌ Prescription item not found!")
            return
        
        print(f"\nEditing: {item['medicine_name']}")
        print(f"Current Dosage: {item['dosage']}")
        print(f"Current Duration: {item['duration']}")
        
        print("\nWhat would you like to update?")
        print("1. Dosage")
        print("2. Duration")
        choice = input("Enter choice (1-2): ").strip()
        
        if choice == "1":
            new_value = input("Enter new dosage: ").strip()
            if not new_value:
                print("❌ Dosage cannot be empty!")
                return
            cursor.execute("UPDATE Prescription_Items SET dosage = %s WHERE item_id = %s", 
                         (new_value, item_id))
        elif choice == "2":
            new_value = input("Enter new duration: ").strip()
            if not new_value:
                print("❌ Duration cannot be empty!")
                return
            cursor.execute("UPDATE Prescription_Items SET duration = %s WHERE item_id = %s", 
                         (new_value, item_id))
        else:
            print("❌ Invalid choice, no changes made")
            return
        
        conn.commit()
        print("✅ Prescription item updated successfully!")
        
    except mysql.connector.Error as err:
        conn.rollback()
        print(f"❌ Database error: {err}")
    except Exception as e:
        conn.rollback()
        print(f"❌ Error: {str(e)}")
    finally:
        cursor.close()
        conn.close()

def remove_prescription_item():
    """Remove medicine from prescription and restock"""
    view_prescription_items()
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    try:
        item_id = input("\nEnter Item ID to remove: ").strip()
        if not item_id.isdigit():
            print("❌ Invalid item ID!")
            return
        
        # Get item details for confirmation
        cursor.execute("""
        SELECT pi.*, m.name as medicine_name
        FROM Prescription_Items pi
        JOIN Medicines m ON pi.med_id = m.med_id
        WHERE pi.item_id = %s
        """, (item_id,))
        
        item = cursor.fetchone()
        if not item:
            print("❌ Prescription item not found!")
            return
        
        confirm = input(f"Remove {item['medicine_name']} from prescription? (y/n): ").lower()
        if confirm != 'y':
            print("❌ Removal cancelled")
            return
        
        # Restock medicine
        cursor.execute("UPDATE Medicines SET stock = stock + 1 WHERE med_id = %s", (item['med_id'],))
        # Delete prescription item
        cursor.execute("DELETE FROM Prescription_Items WHERE item_id = %s", (item_id,))
        
        conn.commit()
        print("✅ Medicine removed from prescription and stock updated!")
        
    except mysql.connector.Error as err:
        conn.rollback()
        print(f"❌ Database error: {err}")
    except Exception as e:
        conn.rollback()
        print(f"❌ Error: {str(e)}")
    finally:
        cursor.close()
        conn.close()

# Update your main menu to include this module
def main_menu():
    while True:
        print("\nHOSPITAL MANAGEMENT SYSTEM")
        print("1. Manage Departments")
        print("2. Manage Doctors") 
        print("3. Manage Patients")
        print("4. Manage Rooms")
        print("5. Manage Appointments")
        print("6. Manage Medicines")
        print("7. Manage Prescriptions")
        print("8. Manage Prescription Items")
        print("9. Exit")
        
        choice = input("Enter your choice (1-9): ")
        
        if choice == "1":
            dept_menu()
        elif choice == "2":
            doctor_menu()
        elif choice == "3":
            patient_menu()
        elif choice == "4":
            room_menu()
        elif choice == "5":
            appointment_menu()
        elif choice == "6":
            medicine_menu()
        elif choice == "7":
            prescription_menu()
        elif choice == "8":
            prescription_items_menu()
        elif choice == "9":
            print("\nThank you for using Hospital Management System!")
            break
        else:
            print("❌ Invalid choice! Please try again.")

main_menu()
# Database Architecture & Implementation

This document provides a technical deep-dive into how the database functions within the Hospital Booking System.

## 1. The Database Engine: SQLite

The application currently uses **SQLite** as its relational database management system (RDBMS).
-   **File-Based**: Unlike PostgreSQL or MySQL which run as separate server processes, SQLite saves the entire database as a single file on the disk (`db.sqlite3` in the project root).
-   **Zero-Configuration**: It requires no setup or credentials, making it ideal for development and prototyping.
-   **Django Integration**: Django comes with a built-in driver for SQLite, so it works out of the box.

## 2. Django ORM (Object-Relational Mapping)

The application does not write raw SQL (e.g., `SELECT * FROM table`). Instead, it uses **Django ORM**.
-   **Concept**: Python classes (Models) represent database tables.
-   **Translation**: When you execute python code like `Doctor.objects.all()`, Django translates this into a SQL query (`SELECT * FROM appointments_doctor`), executes it against `db.sqlite3`, and returns Python objects.

## 3. Database Schema & Relationships

The database is normalized to reduce redundancy. Here is the structural breakdown:

### 3.1. Entity Relationship Diagram (ERD) Conceptualization

```
[User] (Django Built-in)
   |
   | (1 to Many) -> One User can have Many Appointments
   |
[Appointment] <--- (1 to Many) --- [Doctor] <--- (1 to Many) --- [Department]
```

### 3.2. Detailed Tables

#### Table: `auth_user` (Django Standard)
*Stores authentication details.*
-   **Primary Key**: `id` (Integer, Auto-increment)
-   **Fields**: `username`, `password` (hashed), `email`, `first_name`, `last_name`, `is_staff`, `is_superuser`, `last_login`, `date_joined`.

#### Table: `appointments_department`
*Categorizes doctors.*
-   **Primary Key**: `id`
-   **Fields**: 
    -   `name` (Varchar): e.g., "Cardiology".
    -   `description` (Text).
    -   `image` (File Path).

#### Table: `appointments_doctor`
*The medical professionals.*
-   **Primary Key**: `id`
-   **Foreign Key**: `department_id` -> Links to `appointments_department(id)`.
    -   *Constraint*: `ON DELETE CASCADE` (If a department is deleted, all its doctors are deleted).
-   **Fields**:
    -   `name` (Varchar).
    -   `biography` (Text).
    -   `is_online_available`, `is_physical_available` (Booleans).
    -   `start_time`, `end_time` (Time).

#### Table: `appointments_appointment`
*The junction table linking Users and Doctors.*
-   **Primary Key**: `id`
-   **Foreign Key**: `user_id` -> Links to `auth_user(id)`.
-   **Foreign Key**: `doctor_id` -> Links to `appointments_doctor(id)`.
-   **Foreign Key**: `department_id` -> Links to `appointments_department(id)`.
-   **Fields**:
    -   `date` (Date).
    -   `time` (Time).
    -   `status` (Varchar): 'pending', 'confirmed', etc.
    -   `location` (Varchar).
    -   `appointment_type` (Varchar).
-   **Constraints**:
    -   `unique_together`: (`doctor_id`, `date`, `time`)
    -   *Logic*: The database effectively prevents double-booking by rejecting any insert that attempts to schedule the same doctor at the exact same time slot.

## 4. How Data Flows

When a user books an appointment:

1.  **Form Input**: The user selects a doctor, date, and time.
2.  **Validation**: Django validates the data types.
3.  **Instantiation**: A new `Appointment` object is created in memory.
    ```python
    appointment = Appointment(
        user=current_user,
        doctor=selected_doctor,
        date=form_date,
        time=form_time,
        ...
    )
    ```
4.  **Serialization**: calling `appointment.save()` triggers the ORM.
5.  **SQL Transaction**: Django constructs an `INSERT INTO appointments_appointment (...) VALUES (...)` statement.
6.  **Commit**: The data is written to the `db.sqlite3` file.

## 5. Migrations

Changes to the database structure are handled via **Migrations**.
-   When code in `models.py` changes (e.g., adding a new field), we run `python manage.py makemigrations`.
-   This creates a file describing the change.
-   Running `python manage.py migrate` applies those changes to the actual database schema without deleting existing data (in most cases).

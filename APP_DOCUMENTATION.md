# Hospital Booking System - Application Overview

This document provides an in-depth explanation of the Hospital Booking System, describing its architecture, user workflows, and data models.

## 1. System Overview

The Hospital Booking System is a web application built using the **Django** framework. It allows users (typically patients) to register accounts, view hospital departments, browse available doctors, and book appointments (either physical or online).

### Core Technologies
-   **Backend**: Python (Django 6.0.1)
-   **Database**: SQLite (default configuration)
-   **Frontend**: HTML, CSS (Bootstrap-styled), Django Template Language (DTL)
-   **Authentication**: Django's built-in User authentication system

---

## 2. Application Architecture

The project is structured into modular applications, each handling specific domain logic:

### a) `core`
Handles the main landing pages and static information.
-   **Home**: The landing page introducing the hospital.
-   **Static Pages**: About, Services, Blog, Contact.

### b) `accounts`
Manages user authentication and session management.
-   **Registration**: Allows new users to create an account.
-   **Login**: Authenticates existing users. Redirects to the appointment setup page upon success.
-   **Logout**: Ends the user session and redirects to the home page.

### c) `appointments`
The core business logic handling the booking flow.
-   **Models**: `Department`, `Doctor`, `Appointment`.
-   **Views**:
    -   `booking_department`: Lists all available medical departments.
    -   `doctor_list`: Shows doctors within a specific department.
    -   `appointment_create`: The form to schedule a new appointment.
    -   `appointment_confirmation`: Displays success details after booking.

---

## 3. User Workflows (How It Works)

### 3.1. User Registration & Onboarding
1.  **Sign Up**: A user visits the **Sign Up** page.
2.  **Input**: They provide their details (username, password, etc.).
3.  **Process**: The system validates the input and creates a standard Django `User` record.
4.  **Auto-Login**: Upon successful registration, the user is automatically logged in and redirected to the Home page.

### 3.2. Authentication Flow
1.  **Login**: Users visit the **Login** page.
2.  **Credentials**: They enter their username and password.
3.  **Redirect**: Upon successful login, the system is configured (`LOGIN_REDIRECT_URL`) to redirect them directly to the **Department Selection** page (`/appointments/setup/`) to start the booking process immediately.
4.  **Logout**: Clicking logout ends the session and returns the user to the Home page.

### 3.3. Appointment Booking Flow
This is the primary function of the application.

1.  **Department Selection**:
    -   The user views a list of departments (e.g., Cardiology, Neurology).
    -   Clicking a department navigates to the list of doctors in that field.

2.  **Doctor Selection**:
    -   The user sees a list of doctors for the chosen department.
    -   Details include the doctor's name, biography, and availability.
    -   Clicking "Book Now" proceeds to the appointment form for that specific doctor.

3.  **Booking Form**:
    -   **Pre-filled Info**: The form already knows which doctor is being booked.
    -   **User Input**:
        -   **Date**: The desired date for the appointment.
        -   **Time**: The desired time slot.
        -   **Type**: User selects between "Online Consultation" or "In-Person Visit".
    -   **Validation**: The system checks if the time slot corresponds to the doctor's availability (though complex collision detection is a future enhancement).

4.  **Processing**:
    -   The system saves the `Appointment` record.
    -   It links the current logged-in `User` and the selected `Doctor`.
    -   It automatically assigns a location:
        -   **Online**: "Google Meet Link"
        -   **Physical**: "Room 302, 3rd Floor, Main Building" (example static location).

5.  **Confirmation**:
    -   The user is redirected to a unique confirmation page showing their booking details (Doctor, Date, Time, Location).

---

## 4. Data Models (Database Structure)

### Department
Represents a medical subdivision.
-   `name`: Name of the department.
-   `description`: details about services provided.
-   `image`: Illustrative image.

### Doctor
Represents a medical professional belonging to a department.
-   `department`: Link to the `Department` model.
-   `name`: Doctor's full name.
-   `biography`: Professional background.
-   `is_online_available` / `is_physical_available`: Boolean flags for booking types.
-   `start_time` / `end_time`: Availability window (e.g., 09:00 - 17:00).

### Appointment
Represents a booked slot.
-   `user`: Link to the patient.
-   `doctor`: Link to the medical professional.
-   `department`: Stores department reference.
-   `date` / `time`: Schedule details.
-   `appointment_type`: `online` or `physical`.
-   `status`: Current state (`pending`, `confirmed`, `completed`, `cancelled`).
-   `location`: Generated location string.
-   **Unique Constraint**: Enforces that a doctor cannot be booked twice for the exact same date and time.

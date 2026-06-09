# Student Portal Management System

A full-stack Student Portal application built using React.js, Django REST Framework, and MySQL.

## 🚀 Features

- Student Login System
- JWT Authentication
- Student CRUD Operations
- Student Dashboard
- Marks Management
- Attendance Tracking
- Protected REST APIs
- Responsive Bootstrap UI

---

## 🛠️ Technologies Used

### Frontend
- React.js
- React Router
- Axios
- Bootstrap

### Backend
- Python
- Django
- Django REST Framework
- Simple JWT Authentication

### Database
- MySQL

---

## Project Architecture


React Frontend
        |
      Axios
        |
   JWT Authentication
        |
 Django REST Framework
        |
       MySQL


---

## Modules

### Student Module
- Add Student
- View Students
- Update Student
- Delete Student

### Authentication Module
- JWT Token generation
- Protected API access

### Marks Module
- View subject-wise marks

### Attendance Module
- Track total classes
- Track attended classes
- Calculate attendance percentage


---

## API Endpoints

| Method | API | Description |
|---|---|---|
| POST | /api/token/ | Generate JWT Token |
| GET | /api/students/ | Get Students |
| POST | /api/add-student/ | Add Student |
| PUT | /api/update-student/id/ | Update Student |
| DELETE | /api/delete-student/id/ | Delete Student |
| GET | /api/marks/id/ | Student Marks |
| GET | /api/attendance/id/ | Attendance |


---

## Author

Satish Prathipati
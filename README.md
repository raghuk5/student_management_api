# Student Management REST API 🔐🐍

A backend REST API built using **Flask**, **SQLAlchemy**, and **JWT Authentication** to manage student records securely. This project demonstrates real-world backend development concepts such as CRUD operations, authentication, authorization, and database integration.

---

## 🚀 Features

* User Registration & Login
* JWT-based Authentication
* Secure API endpoints
* Student CRUD Operations

  * Create student
  * Get all students
  * Update student
  * Delete student
* RESTful API design
* Database integration using SQLAlchemy

---

## 🛠 Tech Stack

* **Language:** Python
* **Framework:** Flask
* **Authentication:** JWT (Flask-JWT-Extended)
* **Database:** SQLite (can be switched to PostgreSQL/MySQL)
* **ORM:** SQLAlchemy
* **API Testing:** Postman

---

## 📂 Project Structure

```
student_api/
│
├── app.py              # Flask app initialization
├── config.py           # Database configuration
├── database.py         # Database models
├── routes.py           # API routes
├── requirements.txt    # Project dependencies
├── README.md           # Project documentation
└── venv/               # Virtual environment
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/student-api.git
cd student-api
```

### 2️⃣ Create & Activate Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate # Linux/Mac
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run the Application

```bash
python app.py
```

Server will start at:

```
http://127.0.0.1:5000/
```

---

## 🔐 Authentication Flow (JWT)

### ▶ Register User

**POST** `/register`

```json
{
  "username": "admin",
  "password": "admin123"
}
```

### ▶ Login User

**POST** `/login`

```json
{
  "username": "admin",
  "password": "admin123"
}
```

Response:

```json
{
  "access_token": "<JWT_TOKEN>"
}
```

---

## 📌 Using Protected APIs

For all protected routes, add the following header:

```
Authorization: Bearer <JWT_TOKEN>
```

---

## 📚 Student APIs

### ➕ Create Student

**POST** `/students`

```json
{
  "name": "Raghuk",
  "email": "raghuk@gmail.com",
  "age": 21,
  "course": "Python Backend"
}
```

### 📥 Get All Students

**GET** `/students`

### ✏️ Update Student

**PUT** `/students/1`

```json
{
  "course": "Flask Backend Developer"
}
```

### ❌ Delete Student

**DELETE** `/students/1`

---

## 🧪 Testing

All APIs were tested using **Postman** by validating:

* HTTP methods
* JSON payloads
* Authorization headers
* Status codes

---

## 🧠 What I Learned

* Designing RESTful APIs
* Using Flask Blueprints
* JWT authentication & authorization
* Debugging 500 & 404 errors
* Structuring real-world backend projects

---

## 🎯 Future Improvements

* Password hashing (bcrypt)
* Role-based access (Admin/User)
* Pagination & filtering
* Refresh tokens
* Deployment (Render / Railway)

---

## 👤 Author

Raghunathan K
Python Developer | Fresher
GitHub: https://github.com/raghuk5
LinkedIn: https://linkedin.com/in/raghunk

---

⭐ If you found this project useful, give it a star!

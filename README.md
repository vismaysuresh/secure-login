🔐 Secure Login System with Role-Based Access Control (RBAC)
📌 Project Overview

This project is a secure web-based authentication system developed using Flask (Python).
It implements user registration, login, role-based access control (RBAC), and multiple security mechanisms to protect against common web attacks.

The system supports Admin and User roles with restricted access to sensitive functionalities.

🎯 Objectives

Implement secure user authentication and authorization

Apply role-based access control (RBAC)

Use password hashing and JWT authentication

Prevent brute-force attacks and unauthorized access

Gain practical experience in secure web application development



🛠️ Technologies Used
Technology	            Purpose
Python 3               	Backend language
Flask                  	Web framework
Flask-SQLAlchemy	      Database ORM
SQLite	                Database
Flask-Bcrypt          	Password hashing
Flask-JWT-Extended    	JWT authentication
Flask-Limiter         	Rate limiting
HTML & CSS            	Frontend
Git & GitHub	          Version control

secure-login-system/
│
├── app.py                 # Main Flask application
├── config.py              # Configuration settings
├── models.py              # Database models
├── requirements.txt       # Dependencies
│
├── templates/
│   ├── register.html      # User registration page
│   ├── login.html         # User login page
│   ├── admin.html         # Admin dashboard
│   └── user.html          # User dashboard
│
├── static/
│   └── style.css          # CSS styles (optional)
│
└── database.db            # SQLite database (ignored in GitHub)


🔐 Features

User Registration & Login

Secure Password Hashing (bcrypt)

JWT-based Authentication

Role-Based Access Control (Admin/User)

Admin Dashboard to view users

Rate Limiting (Brute-force protection)

Account Lockout after multiple failed attempts

Email Validation

SQL Injection Prevention using ORM

🚀 Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/YOUR_USERNAME/secure-login-system.git
cd secure-login-system


python -m venv venv


venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Run the Application
python app.py


5️⃣ Open in Browser

Registration: http://127.0.0.1:5000/register

Login: http://127.0.0.1:5000/login

🧪 Testing Scenarios

Duplicate email registration

Invalid login credentials

Account lockout after 5 failed attempts

User trying to access admin page

JWT-protected routes access

🛡️ Security Concepts Implemented

Authentication vs Authorization

Password Hashing

JWT Token Security

Role-Based Access Control

Brute-force attack prevention

Secure input validation

🙌 Author

Vismay Suresh

Cybersecurity & Web Development Enthusiast

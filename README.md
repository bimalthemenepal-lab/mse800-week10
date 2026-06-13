# Week 10 — Class Activity
# Login & Signup System

## Overview

This project is a simple Login and Signup System developed in Python using SQLite. The application allows users to create an account, log in to the system, reset their password, and view their profile information. The project is designed with separate modules to make the code maintainable, scalable, and easy to understand.

## Features

* User registration (Signup)
* User login authentication
* Forgot password functionality
* User dashboard
* Stores personal information:

  * Full Name
  * Date of Birth
  * Email Address
  * Password
* SQLite database integration
* Modular and maintainable code structure

## Project Structure

activity_week_10/
│
├── main.py
├── database.py
├── auth.py
├── user.py
├── users.db
├── README.md
└── activity.md


## File Description

### main.py

Controls the main menu and allows users to:

* Sign up
* Log in
* Reset password
* Exit the application

### database.py

Responsible for:

* Connecting to the SQLite database
* Creating the users table

### auth.py

Handles:

* User registration
* User login
* Forgot password functionality

### user.py

Contains the user dashboard and displays:

* Full name
* Date of birth
* Email address
* Logout option

## Database Schema

The system stores the following information:

| Field     | Description      |
| --------- | ---------------- |
| id        | Unique user ID   |
| full_name | User's full name |
| dob       | Date of birth    |
| email     | Email address    |
| password  | User password    |

## How to Run

1. Open Terminal.
2. Navigate to the project folder:

bash
cd activity_week_10


3. Run the program:

bash
python main.py


## Example Menu

===== Login & Signup System =====

1. Signup
2. Login
3. Forgot Password
4. Exit


## Technologies Used

* Python 3
* SQLite3



## GitHub Repository
https://github.com/bimalthemenepal-lab/mse800-week10

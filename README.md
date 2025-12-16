# Django User Authentication System

A simple and clean user authentication system built with Django.
This project includes user registration, login, logout, and a user profile page with a custom user model.

## Features
- Custom User Model using email as the primary authentication field
- User registration with email and password
- Login & Logout functionality
- Automatic user profile creation after registration
- Protected profile page using login_required
- Clean and simple UI with HTML & CSS
- SQLite database (default Django setup)

## Technologies Used
- Python 3.x
- Django 4.x
- SQLite
- HTML5
- CSS3

## Project Structure
tamrin_farzad/
manage.py
account/
models.py
views.py
forms.py
templates/
login.html
register.html
profile.html
static/
css/
login.css
register.css
profile.css
user_system/
settings.py
urls.py
wsgi.py
README.md

## Installation & Run
git clone https://github.com/USERNAME/REPOSITORY_NAME.git
cd REPOSITORY_NAME
python -m venv venv
venv\Scripts\activate
pip install django
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
Open browser at: http://127.0.0.1:8000/

## Author
Farzad

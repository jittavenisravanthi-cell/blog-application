# Django Blog Application - Setup Instructions

## Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

## Step-by-Step Installation

### 1. Clone or Download the Project
Make sure you are in the project root directory: `c:/Users/Yasashwi javidi/blog_project`

### 2. Install Dependencies
Run the following command to install required packages:
```bash
pip install django django-crispy-forms crispy-bootstrap5 pillow django-ckeditor
```

### 3. Database Setup
The project uses SQLite by default. Run migrations to set up the database schema:
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create a Superuser (Admin)
To access the Django Admin panel, create an admin account:
```bash
python manage.py createsuperuser
```
Follow the prompts to enter username, email, and password.

### 5. Run the Development Server
Start the local server:
```bash
python manage.py runserver
```
The application will be available at `http://127.0.0.1:8000/`.

## Accessing Key Areas
- **Home:** `http://127.0.0.1:8000/`
- **Admin Panel:** `http://127.0.0.1:8000/admin/`
- **Login/Register:** Accessible via the navigation bar.
- **Profile:** Accessible via the user dropdown after logging in.

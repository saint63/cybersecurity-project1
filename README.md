# Student Portal - Cyber Security Base Project 1
As a teacher, I have built a student management portal that authenticates users, and stores student information and grades. The reason I built it was to investigate web application security. I investigated five OWASP vulnerabilities which were A01: Broken Access Control, A02: Cryptographic Failures, A03: Injection, A07: Identification and Authentication Failures, A09: Security Logging and Monitoring Failures. I have learned how to identify, fix, and test security vulnerabilities.

## Installation Requirements

- Python 3.13
- Django 6.1.2
- Django Axes 9.1.0

## Installation

### 1. Installation dependencies

```bash
python -m pip install -r requirements.txt
```

### 2. Configure the secret key (Window Powershell)

```powershell
$env:DJANGO_SECRET_KEY = python -c "from django.core.management.utils import get_random_secret_key;print(get_random_secret_key())"
```

### Alternative: Configure the secret key (Linux/macOS)

```bash
export DJANGO_SECRET_KEY="$(python3 -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')"
```

### 3. Apply database migration

```bash
python manage.py migrate
```

### 4. Create an administrator account

```bash
python manage.py createsuperuser
```

### 5. Start the development server

```bash
python manage.py runserver
```

Open the application at http://127.0.0.1:8000/

Open the administration panel at http://127.0.0.1:8000/admin/

### 6. Create test user accounts

These are the steps needed:
1. Open http://127.0.0.1:8000/admin/
2. Log in using the administrator credentials.
3. Locate Users under Authentication and Authorization.
4. Click Add.
5. Enter john as the username.
6. Enter and confirm a test password
7. Click save
8. Ensure Active is checked, while Staff status and Superuser status remain unchecked.
9. Click Save again.
10. Repeat the process to create another user named Mary.

### 7. Create and link student records

Follow these steps:
1. Open the Django administration panel.
2. Locate Students and click Add.
3. Enter the first student's information using the table below.
4. Select john in the User field.
5. Click Save.
6. Repeat the process for Mary, selecting mary in the User field.

Field   Student1            Student 2
Name    John Smith          Mary Johnson
Email   john@example.com    mary@example.com
Grade   85                  92
User    john                mary

### 8. Log in as a student

Follow these steps:
1. Log out of the administrator account.
2. Open http:// 127.0.0.1.8000/accounts/login/
3. Log in using John's username and test password.
4. Verify that John's dashboard displays his name, email, and grade.
5. Log out and repeat the process using Mary's account.

## Security Notice

This application was created for cybersecurity education only. It contains intentional security vulnerabilities for demonstration purposes. It uses fictional student information and must NOT be deployed in production.

## Dependency between A01 and A09
1. A01 decides whether a student is authorized to access a specific student record while A09 records denied or unavailable student record requests in security.log.
2. A01 must be enabled when reproducing the unauthorized access logging evidence for A09.
3. The A09 fix consists of the logging statement in students/views.py and the logging configuration in studentportal/settings.py.
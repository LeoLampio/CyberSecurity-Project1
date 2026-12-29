# CyberSecurity-Project1
Cyber Security Base 2026 - Introduction to Cyber Security: MOOC Course Project

The app contains 4 flaws from [OWASP 2021](https://top10.owasp.org/2021/) + CSRF

## Flaws in this project

### 1. Injection (SQL Injection)
[myproject/users/views.py](https://github.com/LeoLampio/CyberSecurity-Project1/blob/main/myproject/users/views.py#L17)

### 2. Identification and Authentication Failures (Storing Password in Plain Text)
[myproject/users/models.py](https://github.com/LeoLampio/CyberSecurity-Project1/blob/main/myproject/users/models.py#L11)

If you made an account before fixing the flaw, then you can apply the fix to said account by running the code below. Make sure to fix the flaw in the code before doing this.
```
cd myproject

python manage.py shell

from users.models import hash_all_existing_users_passwords
hash_all_existing_users_passwords()
```

### 3. Broken Access Control (A User Can See Another User's Notes)
[myproject/notes/views.py](https://github.com/LeoLampio/CyberSecurity-Project1/blob/main/myproject/notes/views.py#L47)

### 4. Cross-Site Request Forgery (CSRF)
[myproject/mysite/settings.py](https://github.com/LeoLampio/CyberSecurity-Project1/blob/main/myproject/mysite/settings.py#L44)

[myproject/templates/register.html](https://github.com/LeoLampio/CyberSecurity-Project1/blob/main/myproject/templates/register.html#L12)

[myproject/templates/login.html](https://github.com/LeoLampio/CyberSecurity-Project1/blob/main/myproject/templates/login.html#L12)

[myproject/templates/add_note.html](https://github.com/LeoLampio/CyberSecurity-Project1/blob/main/myproject/templates/add_note.html#L12)

[myproject/templates/view_note.html](https://github.com/LeoLampio/CyberSecurity-Project1/blob/main/myproject/templates/view_note.html#L20)

[myproject/templates/delete_account.html](https://github.com/LeoLampio/CyberSecurity-Project1/blob/main/myproject/templates/delete_account.html#L14)

### 5. Vulnerable and Outdated Components (Outdated sqlparse Component)
[requirements.txt](https://github.com/LeoLampio/CyberSecurity-Project1/blob/main/requirements.txt)

After fixing the flaw, install dependencies again.
```
cd CyberSecurity-Project1

pip install -r requirements.txt
```

If you want to see the newest up to date versions, run the command below.
```
pip list --outdated
```

## How to run the application

> [!NOTE]
> Requires python and django to be installed

### Clone repository

```
git clone https://github.com/LeoLampio/CyberSecurity-Project1.git
```

### Create virtual environment

```
cd CyberSecurity-Project1

python -m venv venv
```

### Activate virtual environment

Linux/Mac
```
source venv/bin/activate
```

Windows
```
venv\Scripts\activate
```

### Install dependencies

```
pip install -r requirements.txt
```

### Initialize database

```
cd myproject

python manage.py makemigrations

python manage.py migrate
```

### Start the application

```
python manage.py runserver
```

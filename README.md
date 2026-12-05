# CyberSecurity-Project1
Cyber Security Base 2026 - Introduction to Cyber Security: MOOC Course Project

## How to run the application

### Clone repository

```
git clone https://github.com/LeoLampio/CyberSecurity-Project1.git
```

### Create virtual environment

```
cd CyberSecurity-Project1

python -m venv venv

source venv/bin/activate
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

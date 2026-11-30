# Campus Event & Workshop Portal

A Django application for managing departmental workshops, speaker details, participant accounts, profile photos, workshop proposals, and paginated workshop listings.

## 1. Run locally (fastest)

Open a terminal in this folder:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/

The project uses SQLite by default so it runs immediately. Django ORM is used throughout.

## 2. Use your local MySQL database (optional)

Create a database in MySQL:

```sql
CREATE DATABASE exam_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Set these environment variables in PowerShell before running Django:

```powershell
$env:DB_ENGINE="mysql"
$env:DB_NAME="exam_db"
$env:DB_USER="root"
$env:DB_PASSWORD="YOUR_MYSQL_PASSWORD"
$env:DB_HOST="127.0.0.1"
$env:DB_PORT="3306"
```

Then run:

```powershell
python manage.py migrate
```

If `mysqlclient` installation is unavailable, install it separately using:
`python -m pip install mysqlclient`

## 3. Main features

- Workshop create, list, detail, update, and delete using Django ORM.
- Login, logout, and signup.
- Profile photo upload and replacement (JPG/JPEG/PNG/WEBP, maximum 2 MB).
- Server-side validation for required fields, email, future date, positive seat limit, and duration.
- Workshop proposal submission and proposal list for the logged-in user.
- Five workshops per page, with previous/next/page links and invalid-page handling.
- Reusable base template, dynamic status badges, CSRF tokens, and responsive CSS.
- Django admin.

## 4. Git commands

```bash
git init
git add .
git commit -m "Initial workshop portal"
git add .
git commit -m "Add workshop CRUD and validation"
git add .
git commit -m "Add authentication profile uploads and pagination"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/workshop-portal.git
git push -u origin main
```

## 5. Deployment notes

Set `DEBUG=False`, configure `ALLOWED_HOSTS`, set a strong `DJANGO_SECRET_KEY`, configure persistent media storage, and run `collectstatic` on the hosting platform. PythonAnywhere free accounts use SQLite; hosted MySQL is not included in the free plan. For a quick demo, deploy with SQLite or use a paid/external MySQL service.

For production, set environment variables:
- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG=False`
- `DJANGO_ALLOWED_HOSTS=yourusername.pythonanywhere.com`

Then run:
```bash
python manage.py migrate
python manage.py collectstatic --noinput
```

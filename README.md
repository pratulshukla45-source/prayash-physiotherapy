# Prayash Healthcare Physiotherapy

A full-stack physiotherapy clinic website built with **Python, Django, HTML5, CSS3, and JavaScript**. The platform provides clinic information, online appointment requests, patient reviews, email notifications, and a doctor dashboard for managing clinic activities.

## Official Website

**https://prayashealthcarephysiotherapy.com**

## Other Deployment URLs

- **Render:** https://prayash-physiotherapy.onrender.com/
- **PythonAnywhere:** https://pratul45.pythonanywhere.com/

## Features

### Patient Website
- Responsive design for desktop and mobile.
- Clinic, doctor, and physiotherapy service information.
- Online appointment request form.
- Patient review submission.
- Reviews require doctor approval and patient consent before public display.
- Google Review link.
- WhatsApp and contact options.

### Doctor Dashboard
- Secure doctor login.
- View and manage appointment requests.
- Update appointment statuses: Pending, Confirmed, Completed, Rejected.
- Review moderation and approval.
- Dashboard notifications.
- Browser notification support.
- Mark individual or all notifications as read.

### Email Notifications
- New appointment request notifications.
- Appointment-related email updates.
- New patient review notifications.
- Gmail SMTP integration through environment variables.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| Django Templates | Dynamic HTML rendering |
| HTML5 | Page structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend interactions |
| SQLite | Local development and existing PythonAnywhere setup |
| PostgreSQL | Render production database |
| Gunicorn | Production WSGI application server |
| WhiteNoise | Static file serving |
| Psycopg | PostgreSQL database driver |
| dj-database-url | Database URL configuration |
| Git & GitHub | Version control |
| PythonAnywhere | Hosting |
| Render | Hosting |

## Project Structure

```text
prayash-physiotherapy/
│
├── config/
│   ├── settings.py
│   ├── settings_render.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── core/
│   ├── migrations/
│   ├── static/
│   │   ├── css/
│   │   ├── images/
│   │   └── js/
│   ├── templates/
│   │   └── core/
│   │       ├── home.html
│   │       ├── doctor_login.html
│   │       └── doctor_dashboard.html
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── staticfiles/
├── build.sh
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
└── db.sqlite3
```

## Local Development Setup

### 1. Clone the Repository

```bash
git clone https://github.com/pratulshukla45-source/prayash-physiotherapy.git
cd prayash-physiotherapy
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate on Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

- `SECRET_KEY`
- `DJANGO_DEBUG`
- `DJANGO_ALLOWED_HOSTS`
- `DJANGO_CSRF_TRUSTED_ORIGINS`
- `EMAIL_HOST_USER`
- `EMAIL_HOST_PASSWORD`
- `DEFAULT_FROM_EMAIL`
- `CLINIC_NOTIFICATION_EMAIL`

Never commit actual secret keys, passwords, database URLs, or email credentials to GitHub.

### 5. Apply Database Migrations

```bash
python manage.py migrate
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

Open: http://127.0.0.1:8000/

## Deployment

### PythonAnywhere
The existing PythonAnywhere deployment is maintained separately.

### Render
The project also has a separate Render deployment.

- Repository: `pratulshukla45-source/prayash-physiotherapy`
- Branch: `main`
- Build command: `./build.sh`
- Production settings: `config.settings_render`
- Application server: Gunicorn
- Database: Render PostgreSQL
- Static files: WhiteNoise

The `build.sh` script installs dependencies, applies database migrations, and collects static files.

The Render database is separate from the local SQLite database and the existing PythonAnywhere database.

## Security and Maintenance

- Keep `DEBUG=False` in production.
- Store secret keys and credentials in environment variables.
- Never upload `.env` files, database credentials, or production secrets to GitHub.
- Keep database files, virtual environments, and generated backups out of version control.
- Back up the production database before important migrations.
- Test appointment booking, reviews, notifications, and email workflows after deployment.

## Developer

**Pratul Shukla**

- GitHub: https://github.com/pratulshukla45-source
- Repository: https://github.com/pratulshukla45-source/prayash-physiotherapy
- Portfolio: https://pratulshukla45-source.github.io/My-Portfolio/

---

Built with Python and Django.

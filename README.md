# Prayash Healthcare Physiotherapy

A full-stack physiotherapy clinic website built with **Python, Django, HTML, CSS, and JavaScript**. It provides clinic information, online appointment requests, patient reviews, and a doctor dashboard for managing clinic activity.

## Live Website

**[Visit Prayash Physiotherapy](https://pratul45.pythonanywhere.com/)**

## Features

### Patient Website
- Responsive design for desktop and mobile.
- Clinic, doctor, and physiotherapy service information.
- Online appointment request form.
- Patient review submission.
- Reviews require doctor approval before public display.
- Separate Google Review link.
- WhatsApp and contact options.

### Doctor Dashboard
- Doctor login and dashboard.
- View and manage appointment requests.
- Update appointment status.
- Review moderation and approval.
- Dashboard notifications.
- Browser notification support.

### Email Notifications
- New appointment request notifications.
- Patient appointment-related email updates.
- New patient review notifications.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend |
| Django | Web framework |
| HTML5 | Page structure |
| CSS3 | Styling |
| JavaScript | Frontend interactions |
| SQLite | Current deployed database |
| Git & GitHub | Version control |
| PythonAnywhere | Hosting |

## Project Structure

```text
prayash-physiotherapy/
├── config/
├── core/
│   ├── migrations/
│   ├── static/
│   │   ├── css/
│   │   ├── images/
│   │   └── js/
│   ├── templates/
│   │   └── core/
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── manage.py
├── requirements.txt
└── .gitignore
```

## Run Locally

### 1. Clone Repository

```bash
git clone https://github.com/pratulshukla45-source/prayash-physiotherapy.git
cd prayash-physiotherapy
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Configure these variables in your local environment:

- `SECRET_KEY`
- `DJANGO_DEBUG`
- `DJANGO_ALLOWED_HOSTS`
- `EMAIL_HOST_USER`
- `EMAIL_HOST_PASSWORD`
- `DEFAULT_FROM_EMAIL`
- `CLINIC_NOTIFICATION_EMAIL`

Never upload actual passwords, secret keys, or email credentials to GitHub.

### 5. Apply Database Migrations

```bash
python manage.py migrate
```

### 6. Run Development Server

```bash
python manage.py runserver
```

Open: http://127.0.0.1:8000/

## Deployment

The project is currently deployed on PythonAnywhere.

Live Website: https://pratul45.pythonanywhere.com/

The custom domain has been purchased through HostyCare but is awaiting owner approval and configuration.

## Security and Maintenance

- Keep secret keys and email credentials out of GitHub.
- Do not upload database files, virtual environments, or local backups.
- Back up the production database before applying migrations.
- Test appointment and review workflows after deployment.

## Developer

**Pratul Shukla**

- GitHub: https://github.com/pratulshukla45-source
- Repository: https://github.com/pratulshukla45-source/prayash-physiotherapy

---

Built with Python and Django.
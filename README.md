# Prayash Healthcare Physiotherapy

A dynamic, full-stack physiotherapy clinic website developed using **Python Django**, HTML, CSS, and JavaScript. The website helps patients explore physiotherapy services, request appointments, and allows the doctor to manage appointment records through a secure dashboard.

## 🌐 Live Demo

[Visit Website](https://pratul45.pythonanywhere.com/)

## 📌 Project Overview

Prayash Healthcare Physiotherapy is a web-based clinic management solution designed to provide patients with an easy way to access clinic information and request appointments online.

The project includes a patient-facing website and a doctor dashboard for managing appointment requests.

## ✨ Features

- **Responsive Website:** User-friendly interface for desktop and mobile devices.
- **Appointment Booking:** Patients can submit appointment requests through an online form.
- **Appointment Management:** Doctor can view and manage appointment records.
- **Doctor Login:** Authentication-based access to the doctor dashboard.
- **Appointment Status Management:** Manage appointment statuses.
- **Email Notifications:** Email configuration for appointment notifications.
- **Service Information:** Display physiotherapy services and clinic information.
- **Interactive UI:** Navigation, buttons, and interactive frontend elements.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML5 | Website structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend interactions |
| SQLite / Configured Database | Data storage |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
prayash-physiotherapy/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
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
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── manage.py
├── requirements.txt
└── .gitignore
```

## ⚙️ Installation & Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/pratulshukla45-source/prayash-physiotherapy.git
```

### 2. Navigate to Project Directory

```bash
cd prayash-physiotherapy
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment (Windows)

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

The project uses environment variables for sensitive settings such as Django secret key and email credentials.

Set the following variables in your local environment:

```text
SECRET_KEY=your-secret-key
EMAIL_HOST_USER=your-email
EMAIL_HOST_PASSWORD=your-email-app-password
DEFAULT_FROM_EMAIL=your-email
CLINIC_NOTIFICATION_EMAIL=clinic-email
```

Do not share or commit actual credentials to GitHub.

### 7. Apply Database Migrations

```bash
python manage.py migrate
```

### 8. Run Development Server

```bash
python manage.py runserver
```

Open the following URL in your browser:

```text
http://127.0.0.1:8000/
```

## 🔐 Security Notes

- Secret keys and email credentials are managed through environment variables.
- Database files, virtual environments, and local backup files are excluded using `.gitignore`.
- Never upload passwords, API keys, or other sensitive credentials to a public repository.

## 🚀 Deployment

The project is deployed on PythonAnywhere.

Live Website: https://pratul45.pythonanywhere.com/

## 👨‍💻 Developer

**Pratul Shukla**

- GitHub: [pratulshukla45-source](https://github.com/pratulshukla45-source)
- Project Repository: [Prayash Healthcare Physiotherapy](https://github.com/pratulshukla45-source/prayash-physiotherapy)

---

⭐ If you find this project useful, feel free to explore the repository.

**Built with Python Django.**

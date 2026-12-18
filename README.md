🏋️ FormaFit Studio 

 Gym Management & Workout Tracking Web Application

Strength looks good on you.

FormaFit Studio is a responsive fitness management application developed with **Python and Django**. It brings workouts, membership subscriptions, daily attendance, workout history, and simulated payments together in one platform.

Status:Completed and deployed as an academic demonstration project.

[🌐 Live Website](https://kishorevertex.pythonanywhere.com/) · [💻 GitHub Repository](https://github.com/kishorevertex/FormaFit-Studio)

---

 ✨ Key Features

- **Premium animated interface** — Luxury espresso-and-bronze styling, a 3D-style welcome experience, and responsive navigation.
- **User accounts** — Registration, login, logout, and a personalized dashboard.
- **Workout library** — 10 workout plans and 40 exercises.
- **Progress tracking** — Mark workouts as completed and review workout history.
- **Membership management** — Standard, Pro, and Premium plans with subscription activation.
- **Simulated checkout** — Demonstrates payment outcomes; successful demo payments activate membership and send confirmation emails.
- **Daily attendance** — Check-in with duplicate check-in prevention for the same day.
- **Contact notifications** — Contact form sends email notifications.
- **Admin dashboard** — Django Admin for managing application records.

> **Payment notice:** The checkout is simulated for educational purposes. **No real money is charged or transferred.**

 🎯 Project Objective

To simplify everyday gym-management tasks and give members one place to explore workout plans, track completed workouts, view membership status, and record attendance.

 🛠️ Technology Stack

| Layer | Technology |
| --- | --- |
| Backend | Python, Django |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite3 |
| Authentication | Django authentication |
| Email | SMTP / Gmail notifications |
| Version control | Git and GitHub |
| Deployment | PythonAnywhere |

🧩 Django Application Modules

| App | Responsibility |
| --- | --- |
| `core` | Home, About, and Contact pages |
| `accounts` | Registration, authentication, and member dashboard |
| `workouts` | Workout plans, exercises, and workout logs |
| `memberships` | Membership plans, subscriptions, attendance, and demo payments |

 🗃️ Main Database Models

- **Workouts:** `WorkoutPlan`, `Exercise`, `WorkoutLog`
- **Memberships:** `MembershipPlan`, `MemberSubscription`, `Attendance`, `Payment`
- **Users:** Django's authentication user model

Django ORM handles model-based database queries and relationships.

 🔄 How the Application Works

1. A member registers or logs in.
2. The dashboard displays fitness and membership information.
3. The member browses workout plans and marks workouts complete.
4. Completed activity appears in workout history.
5. The member chooses a membership plan and opens the **demo checkout**.
6. A successful simulated payment records the outcome, activates the membership, and sends a confirmation email.
7. The member checks in for the day; repeat check-ins are prevented.
8. Administrators manage records through Django Admin.

 🖼️ Project Screenshots

Screenshots of the welcome page, dashboard, workouts, membership plans, and attendance can be added here later. Avoid including personal data or administrator credentials in screenshots.

 ⚙️ Local Installation

**Prerequisites:** Python, Git, and a terminal.

 1. Clone the repository

```bash
git clone https://github.com/kishorevertex/FormaFit-Studio.git
cd FormaFit-Studio
```

 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

 3. Install dependencies

```bash
pip install -r requirements.txt
```

 4. Configure environment variables

Create a private `.env` file in the project root with the configuration required by `FormaFit_New/settings.py`.

Common project settings include:

```dotenv
DJANGO_SECRET_KEY=replace-with-a-unique-secret
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
```

For email functionality, configure `FORMAFIT_EMAIL_USER`, `FORMAFIT_EMAIL_PASSWORD`, and `FORMAFIT_CONTACT_EMAIL` privately. **Never commit real credentials or `.env` to GitHub.**

 5. Initialize the database and start the server

```bash
python manage.py migrate
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser.

To access Django Admin, create an administrator account if needed:

```bash
python manage.py createsuperuser
```

> A fresh installation may need workout and membership sample data added through Django Admin or the project's seed scripts.

☁️ Deployment

**Hosting:** PythonAnywhere  
**Live URL:** https://kishorevertex.pythonanywhere.com/

The deployed application uses a Python virtual environment, installed requirements, Django migrations, collected static files, environment configuration, and a WSGI entry point.

Common deployment checks:

```bash
python manage.py check
python manage.py migrate
python manage.py collectstatic --noinput
```

Reload the web app from the PythonAnywhere **Web** dashboard after deploying changes. Back up the live SQLite database before significant updates.

 🔐 Security Notes

- Django authentication and password hashing are used for member accounts.
- CSRF protection is important for state-changing forms.
- The deployed configuration uses `DEBUG=False` and an appropriate `ALLOWED_HOSTS` setting.
- Keep Django secret keys and email credentials in private environment variables.
- Use HTTPS for the live website.
- Do not upload private database backups or user information to a public repository.
- A security review would be required before any commercial deployment.

 ⚠️ Current Limitations

- Payments are **simulated**; there is no real payment processing or refund integration.
- Workout plans are predefined, not generated by an AI coach.
- Attendance uses a daily check-in, not QR or biometric verification.
- Trainer booking, scheduling calendars, and advanced analytics are not currently included.
- SQLite3 is appropriate for this academic demonstration, but scaling may require different infrastructure.

 🧪 Testing Summary

The following workflows were tested during project development and deployment:

- [✅] Registration and login
- [✅] Workout listing, completion, and history
- [✅] Successful simulated payment and membership activation
- [✅] Successful-payment confirmation email
- [✅] Contact-form email notification
- [✅] Daily attendance duplicate check-in message
- [✅] Mobile navigation and responsive layout
- [✅] Complete end-to-end verification of failed and cancelled demo payments

 🚀 Future Enhancements

- Workout progress analytics and charts
- QR-code attendance
- Workout scheduling calendar
- Personal trainer booking
- Body measurement tracking
- Optional personalized workout recommendations
- Production-grade payment integration after security and compliance review

 👨‍💻 Developer

**Kishore T** — Python Full-Stack Developer  
[GitHub Profile](https://github.com/kishorevertex)

**FormaFit Studio — Strength looks good on you.**

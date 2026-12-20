# Hospital API (SW402 – Reusable Software Architecture Mini-Project)

Django REST API for a hospital, built with the same steps as the course demo (Vodafone_api, sections 1–7).
Views: **FBV** (function based views) and **ViewSets** only. Bonus: **Django Signals**.

## Scenario

A hospital has patients and doctors. A patient books an appointment with a doctor at a date and time.
Every appointment has a status: **Pending → Scheduled → Completed**.

| Entity | Fields |
|---|---|
| Patient | name, age, gender (Male / Female), phone_number, email (at least one of phone or email) |
| Doctor | name (unique), email (unique), specialization, experience_years |
| Appointment | patient, doctor, appointment_date (date + time), status (Pending / Scheduled / Completed) |

**Rules**
1. A patient must enter a phone number or an email; both are unique.
2. Gender is Male or Female only.
3. A doctor's name and email are unique.
4. A new appointment starts as Pending.
5. A doctor cannot have two appointments at the same date and time.
6. Only a Pending appointment can be Scheduled, and only a Scheduled appointment can be Completed.

## Where is everything

```
Hospital_API/
├── manage.py
├── requirements.txt
├── Hospital_API.postman_collection.json
├── docs/erd.png
├── hospital_api/          # project: settings.py, urls.py, wsgi.py
└── hospital/              # app
    ├── models.py          # Patient, Doctor, Appointment
    ├── serializers.py
    ├── views.py           # ALL the views (FBV + ViewSets)
    ├── admin.py
    ├── signals.py         # BONUS: the signals
    └── apps.py            # BONUS: ready() connects the signals
```

## Run locally (Windows PowerShell)

```
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py makemigrations hospital
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/api/docs/ (Swagger) and http://127.0.0.1:8000/admin/

## Endpoints

| Method | URL | View | Auth |
|---|---|---|---|
| GET | /FBV/ | FBV static | open |
| GET | /get_all_patients/ , /get_all_doctors/ | FBV + ORM | open |
| GET | /get_patient_by_name/{name}/ | FBV + parameter | open |
| GET, POST | /FBV_get_post_patient/ | @api_view | Token |
| GET, PUT, DELETE | /FBV_getby_put_delete_patient/{pk}/ | @api_view | Token |
| GET, POST, PUT, PATCH, DELETE | /viewset/doctors/ , /viewset/doctors/{id}/ | DoctorViewSet | Token (admin) |
| GET, POST, PUT, PATCH, DELETE | /viewset/appointments/ , /viewset/appointments/{id}/ | AppointmentViewSet | Token or Basic |
| POST | /FBV_book_appointment/ | @api_view | Token |
| PUT | /schedule_appointment/{pk}/ | @api_view | Token |
| PUT | /complete_appointment/{pk}/ | @api_view | Token |
| GET | /doctor_patients/{pk}/ | @api_view | Token |
| GET | /pending_appointments/ | @api_view | Token |
| POST | /api_token/ | obtain_auth_token | open |
| GET | /api/docs/ | Swagger UI | open |

Header for protected endpoints: `Authorization: Token <your token>`
(in Swagger → Authorize, type the word `Token`, a space, then the token).

## Deployment

GitHub keeps the code, PythonAnywhere runs it:
`git push` to GitHub → `git clone` on PythonAnywhere → virtualenv + migrate → Web app (WSGI) → Reload.
Full steps are in the Word documentation.

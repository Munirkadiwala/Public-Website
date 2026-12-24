# Brainybeam

Django project for the Brainybeam public website, customer user panel, and web admin dashboard.

## Week 1 status

- Project skeleton (`brainybeam` settings package, root URL configuration).
- Apps: `content` (public website), `customers`, `orders`, `dashboard`, `payments`, `contact`.
- Models added for `Service`, `Customer`, `Order`, `Payment`, and `Enquiry`; all are registered in the Django admin.
- Shared base template (`templates/base.html`) plus per-app template folders.
- Static files served from `static/`, uploads stored in `media/` (git-ignored except its `.gitkeep`).
- Secret key and debug flag are read from a local `.env` file (see `.env.example`).

## Setup

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env   # then set DJANGO_SECRET_KEY
python manage.py migrate
python manage.py runserver
```

The home page is served at http://127.0.0.1:8000/ and the Django admin at /admin/.

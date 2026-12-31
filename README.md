# BrightPath Learning

A beginner friendly educational website built with Django.

## Run locally

```powershell
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Then open `http://127.0.0.1:8000/` in your browser. Use **Join free** to create an account; Django handles account creation, password hashing, login, and logout.

## Manage quiz questions

Create an admin account with `python manage.py createsuperuser`, then sign in at `http://127.0.0.1:8000/admin/`. Open **Quiz questions** to add, edit, or deactivate questions. The site includes 10 extra editable algebra questions. When logged in as staff, use **Edit this question in Dashboard** beneath a quiz question to open its admin edit form. Answers are checked without regard to surrounding whitespace or letter case.

## Deploy on Render

1. Push this project to a GitHub repository.
2. Sign in to Render and choose **New → Blueprint**. Connect the repository containing `render.yaml` and apply the Blueprint. It creates a Django web service and PostgreSQL database. When the deployment completes, Render gives the site a public `onrender.com` URL.
3. In the web service's **Environment** settings, add `DJANGO_SUPERUSER_USERNAME`, `DJANGO_SUPERUSER_EMAIL`, and `DJANGO_SUPERUSER_PASSWORD`. Trigger a deploy; the build creates the admin account. Remove those three variables after creation.
4. Visit `/admin/` on the public URL and sign in to manage questions.

The included Blueprint uses Render's free plans for a demo. Free web services can sleep when idle, and free PostgreSQL databases expire after 30 days; upgrade the database before expiry to keep your questions and admin data. Existing local SQLite data is not copied automatically.

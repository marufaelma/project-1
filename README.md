# BrightPath Learning

A beginner friendly educational website built with Django.

## Run locally

```powershell
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Then open `http://127.0.0.1:8000/` in your browser. Use **Join free** to create an account; Django handles account creation, password hashing, login, and logout.

The contact form and quiz currently demonstrate the page flow in the browser. They do not yet save submissions or quiz progress to the database.

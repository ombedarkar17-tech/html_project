# Gym Membership

A Django and Django REST Framework application for managing gym members through a Bootstrap web interface or a REST API.

## Requirements

- Python 3.14
- Dependencies listed in `requirements.txt`

## Setup

From the repository root, create and activate the virtual environment, then install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Initialize the SQLite database and run the development server:

```powershell
cd gym_membership
python manage.py makemigrations membersApi
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/members/` for the member management interface.

## API

The REST API is available at `/members/api/members/`. It supports the standard list, create, retrieve, update, and delete operations. `membership_type` uses the model's three defined choices.

## Tests

From the `gym_membership` directory, run:

```powershell
python manage.py test membersApi
```

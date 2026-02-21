# Online Bookstore (Flask)

Online Bookstore application with:
- Admin module
- User module
- Role-based login redirects
- Purchase, Orders, Payments, Profile flows
- Pagination on admin and user listings

## Tech Stack
- Python 3.10+
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Flask-Login
- Authlib
- SQLite

## Project Structure
```text
online_bookstore/
  app.py
  config.py
  extension.py
  models/
  routes/
    api/
    pages/
  services/
  templates/
    pages/       # admin ui
    user/        # user ui
  static/
  migrations/
  seed_data.py
```

## Quick Start
1. Open terminal in project folder:
```powershell
cd "C:\Users\Dell\Desktop\Database Design\online_bookstore"
```

2. Create virtual environment:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies:
```powershell
pip install -r requirements.txt
```

4. Set environment variables (PowerShell):
```powershell
$env:SECRET_KEY="change-this-secret-key"
$env:GOOGLE_CLIENT_ID="your-google-client-id"
$env:GOOGLE_CLIENT_SECRET="your-google-client-secret"
```

5. Run DB migrations:
```powershell
$env:FLASK_APP="app.py"
flask db upgrade
```

6. Seed test data (optional but recommended):
```powershell
python seed_data.py
```

7. Run app:
```powershell
python app.py
```

8. Open:
```text
http://127.0.0.1:5000/login
```

## Default Test Credentials
- Admin
  - Email: `admin@gmail.com`
  - Password: `admin@123`
- User
  - Email: `aarav.sharma@gmail.com`
  - Password: `user@123`

## Feature Overview
- Admin:
  - Dashboard
  - Users / Authors / Categories / Books CRUD
  - Purchase / Orders / Payments
- User:
  - Dashboard
  - Purchase
  - Orders
  - Payments
  - Profile update

## Pagination API Format
List endpoints return:
```json
{
  "items": [],
  "pagination": {
    "page": 1,
    "per_page": 10,
    "total": 0,
    "pages": 0,
    "has_prev": false,
    "has_next": false
  }
}
```

Use query params: `?page=1&per_page=10`

## GitHub Push (New Repository)
1. Initialize git:
```powershell
git init
git add .
git commit -m "Initial commit: online_bookstore"
```

2. Create empty repository on GitHub (do not add README/license there).

3. Link and push:
```powershell
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

## Notes
- `instance/app.db` is ignored in `.gitignore`.
- Uploaded book images are ignored in git except `.gitkeep`.
- Use `python seed_data.py` whenever you need a fresh testing dataset.

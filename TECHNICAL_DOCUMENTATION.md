# Technical Documentation

## 1. Application Summary
This project is a Flask-based Online Bookstore with two role-based modules:
- `admin`
- `user`

Authentication uses Flask-Login and supports form login + Google OAuth callback flow.

## 2. Core Modules

### 2.1 App Bootstrap
- `app.py`
  - creates Flask app
  - initializes extensions
  - registers all page + api blueprints

### 2.2 Extensions
- `extension.py`
  - `db` (SQLAlchemy)
  - `migrate` (Flask-Migrate)
  - `login_manager`
  - `oauth`

### 2.3 Configuration
- `config.py`
  - SQLite DB path
  - upload folder
  - secret key
  - Google client id/secret

## 3. Data Model

### 3.1 User
- Table: `user`
- Key fields:
  - `id`
  - `name`, `email`, `mobile`, `address`
  - `password_hash`
  - `google_id`
  - `role` (`admin` / `user`)

### 3.2 Catalog
- `books`
- `authors`
- `categories`
- junction tables:
  - `book_authors`
  - `book_categories`

### 3.3 Orders and Payments
- `orders`
- `order_items`
- `payment` (one-to-one with `orders`)

## 4. Role and Authorization

### 4.1 Role assignment
- Registration: default `role = user`
- Seed: sets `admin@gmail.com` as admin

### 4.2 Access guards
- `routes/auth_guard.py`
  - `admin_required`
  - `user_required`

### 4.3 Login redirect
- Admin -> `/`
- User -> `/user/dashboard`

## 5. Routing Design

### 5.1 Admin pages
- `/` dashboard
- `/users`, `/authors`, `/categories`, `/books`
- `/purchase`, `/orders`, `/payments`

### 5.2 User pages
- `/user/dashboard`
- `/user/purchase`
- `/user/orders`
- `/user/payments`
- `/user/profile`

### 5.3 APIs
- Admin APIs:
  - `/api/crud/<entity>`
  - `/api/books`
  - `/api/orders`
  - `/api/payment`
- User APIs:
  - `/api/user/books`
  - `/api/user/orders`
  - `/api/user/payments`

## 6. Pagination

All list endpoints now support:
- `page`
- `per_page`

Response contract:
```json
{
  "items": [...],
  "pagination": {
    "page": 1,
    "per_page": 10,
    "total": 100,
    "pages": 10,
    "has_prev": false,
    "has_next": true
  }
}
```

Frontend helper:
- `static/js/crud.js`
  - `renderStandardPagination(...)`

## 7. Setup and Run

```powershell
cd "C:\Users\Dell\Desktop\Database Design\online_bookstore"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:FLASK_APP="app.py"
flask db upgrade
python seed_data.py
python app.py
```

## 8. Seed Data

`seed_data.py` provides:
- 20 users (1 admin + 19 users)
- authors, categories, books
- sample orders and payments

Default credentials:
- Admin: `admin@gmail.com` / `admin@123`
- User: `aarav.sharma@gmail.com` / `user@123`

## 9. Git Workflow

### 9.1 First push to GitHub
```powershell
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/<username>/<repo>.git
git push -u origin main
```

### 9.2 Normal update push
```powershell
git add .
git commit -m "Describe changes"
git push
```

## 10. Recommended Improvements
- Add automated tests (unit + integration)
- Replace SQLite with PostgreSQL for production
- Add env-based secrets (`.env`)
- Add production WSGI server (gunicorn/uwsgi)

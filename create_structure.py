import os

folders = [
    "database",
    "routes",
    "services",
    "templates",
    "static",
    "static/css",
    "static/js",
    "static/images",
    "static/invoices",
    "downloads",
    "logs"
]

files = [
    "app.py",
    "config.py",
    "requirements.txt",
    ".env",
    "README.md",

    "database/__init__.py",
    "database/db.py",
    "database/models.py",
    "database/seed.py",

    "routes/__init__.py",
    "routes/auth.py",
    "routes/dashboard.py",
    "routes/invoice.py",
    "routes/download.py",

    "services/__init__.py",
    "services/auth_service.py",
    "services/invoice_service.py",
    "services/download_service.py",

    "templates/base.html",
    "templates/login.html",
    "templates/dashboard.html",
    "templates/search.html",
    "templates/preview.html",
    "templates/history.html",

    "static/css/style.css",
    "static/js/script.js"
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

for file in files:
    if not os.path.exists(file):
        with open(file, "w", encoding="utf-8"):
            pass

print("=" * 60)
print("Invoice Download Application structure created successfully!")
print("=" * 60)
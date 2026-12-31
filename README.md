# InvoiceSphere – Smart Enterprise Invoice Management Platform

InvoiceSphere is a web-based invoice management application developed using Python Flask and MySQL. It helps users manage, search, view, download, generate and analyze invoices through a centralized platform.

## Key Features

- **Invoice Management:** Search and manage invoices using invoice numbers and vendor names.
- **Invoice Preview:** View invoice documents before downloading.
- **Invoice Download:** Download selected invoices in TIFF format.
- **Invoice Generation:** Generate invoices through the application.
- **OCR Processing:** Extract information from invoice documents using Optical Character Recognition.
- **Analytics Dashboard:** View invoice statistics and analytical insights.
- **Invoice Comparison:** Compare invoice information.
- **Download History:** Track invoice download activities.
- **Email Integration:** Gmail SMTP configuration for email functionality.

## Technology Stack

| Component | Technologies |
|---|---|
| Frontend | HTML, CSS, Bootstrap, JavaScript |
| Backend | Python, Flask |
| Database | MySQL |
| ORM | SQLAlchemy |
| OCR | Python OCR libraries |
| Cloud Platform | AWS EC2 |
| Server | Ubuntu, Gunicorn, Nginx |
| Development Tool | Visual Studio Code |

## Project Structure

```text
InvoiceSphere/
│
├── routes/
├── services/
├── templates/
├── static/
├── database/
├── utils/
├── app.py
├── config.py
├── extensions.py
├── requirements.txt
├── create_tables.py
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/varshithareena-cyber/InvoiceSphere.git
cd InvoiceSphere
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root and configure the following variables:

```env
SECRET_KEY=your_secret_key
DB_HOST=localhost
DB_PORT=3306
DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
MAIL_USERNAME=your_email
MAIL_PASSWORD=your_email_app_password
```

Use your own database and email configuration. Never upload the `.env` file or real credentials to GitHub.

### 5. Run the application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Security

- Application credentials are managed through environment variables.
- Sensitive configuration files are excluded from Git tracking.
- Database access is configured through SQLAlchemy.

## Author

**Varshitha**

MCA Graduate | Python | Flask | MySQL | Web Development

GitHub: [varshithareena-cyber](https://github.com/varshithareena-cyber)

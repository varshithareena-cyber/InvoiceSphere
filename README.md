# InvoiceSphere – Invoice Management Application

InvoiceSphere is a web-based invoice management application developed to simplify invoice handling and provide a centralized platform for searching, viewing, downloading, generating and analyzing invoices.

## Key Features

- **Invoice Search:** Search invoices using invoice numbers and vendor names.
- **Invoice Preview:** View invoice documents before downloading.
- **Invoice Download:** Select and download invoices in TIFF format.
- **Invoice Generation:** Generate invoices through the application.
- **Analytics Dashboard:** View invoice statistics and analytical information.
- **Invoice Comparison:** Compare invoice information.
- **Download History:** View previous invoice download activities.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, Bootstrap, JavaScript |
| Backend | Python, Flask |
| Database | MySQL |
| Database ORM | SQLAlchemy |
| Cloud Platform | AWS EC2 |
| Operating System | Ubuntu |
| Code Editor | Visual Studio Code |

## Project Structure

```text
InvoiceSphere/
│
├── database/
├── routes/
├── services/
├── static/
├── templates/
├── utils/
├── app.py
├── config.py
├── extensions.py
├── requirements.txt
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

Activate the environment:

**Windows**
```bash
venv\Scripts\activate
```

**Ubuntu/Linux**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project directory and configure the required database and application settings.

Do not upload real passwords or secret keys to GitHub.

### 5. Run the application

```bash
python app.py
```

Open the application in your browser at:

```text
http://127.0.0.1:5000
```

## Application Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Generated Invoices
![Generated Invoices](screenshots/generated-invoices.png)

### Invoice Generation
![Invoice Generation](screenshots/invoice-generation.png)

### Analytics Dashboard
![Analytics Dashboard](screenshots/analytics.png)

## Author

**Varshitha**

Master of Computer Applications (MCA)

GitHub: https://github.com/varshithareena-cyber

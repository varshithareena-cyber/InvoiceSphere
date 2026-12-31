from flask import Flask
import webbrowser
from threading import Timer

from config import Config
from database.db import db
from extensions import mail

# ==========================
# Blueprints
# ==========================

from routes.auth import auth_bp
from routes.dashboard import dashboard_bp
from routes.invoice import invoice_bp
from routes.download import download_bp
from routes.history import history_bp
from routes.analytics import analytics_bp
from routes.export import export_bp
from routes.customer_routes import customer_bp
from routes.vendor_routes import vendor_bp
from routes.invoice_generation_routes import invoice_generation_bp
from routes.generated_invoice_routes import generated_invoice_bp
from routes.view_invoice_routes import view_invoice_bp
from routes.pdf_routes import pdf_bp
from routes.email_routes import email_bp
from routes.ocr_routes import ocr_bp
from routes.intelligence_routes import intelligence_bp
print("OCR Blueprint Imported Successfully")

# ==========================
# Flask App
# ==========================

app = Flask(__name__)

app.config.from_object(Config)

# ==========================
# Initialize Extensions
# ==========================

db.init_app(app)

mail.init_app(app)

# ==========================
# Register Blueprints
# ==========================

app.register_blueprint(auth_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(invoice_bp)
app.register_blueprint(download_bp)
app.register_blueprint(history_bp)
app.register_blueprint(analytics_bp)
app.register_blueprint(export_bp)
app.register_blueprint(customer_bp)
app.register_blueprint(vendor_bp)
app.register_blueprint(invoice_generation_bp)
app.register_blueprint(generated_invoice_bp)
app.register_blueprint(view_invoice_bp)
app.register_blueprint(pdf_bp)
app.register_blueprint(email_bp)
app.register_blueprint(ocr_bp)
app.register_blueprint(intelligence_bp)
# ==========================
# Debug Routes
# ==========================

print(app.url_map)

# ==========================
# Auto Open Browser
# ==========================

def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000")


if __name__ == "__main__":
    Timer(1, open_browser).start()
    app.run(host="0.0.0.0", port=5000, debug=True)

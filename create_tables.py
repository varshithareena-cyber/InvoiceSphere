from flask import Flask

from config import Config
from database.db import db

# Import all models
from database.models import *

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

with app.app_context():
    db.create_all()
    print("✅ All tables created successfully!")

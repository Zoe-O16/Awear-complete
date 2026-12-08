#kan hetzelfde blijven
import os

from flask import Flask, render_template, request
from models import *

# Use DATABASE_URL if set (e.g. PostgreSQL), otherwise the bundled SQLite file
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///" + os.path.join(os.path.dirname(os.path.abspath(__file__)), "awear.db"))

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE_URL
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)

def main():
    db.drop_all()
    db.create_all()
    print("Tables created successfully.")

if __name__ == "__main__":
    with app.app_context():
        main()

import csv
import os
from flask import Flask, render_template, request
from models import *
from create import *


# Check for environment variable
if not os.getenv("DATABASE_URL"):
    raise RuntimeError("DATABASE_URL is not set")

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)

#hier moet ik mn scraping tool gaan gebruiken
#dus scrapen, in database laden, en database hier importeren?

def main():
    with open("books.csv", mode="r", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader) #skip header

        for item_id, item_name, brand, material_percentage, material_name in reader:
            # Creaye an item instance
            item = Item(item_id=item_id, item_name=item_name, brand=brand, material_percentage=material_percentage, material_name=material_name)
            db.session.add(item)
            print(f"Added item: {item_name}")

        # Commit the session to save the data to the database
        db.session.commit()

if __name__ == "__main__":
    with app.app_context():
        main()

#kopieer wat hierboven staat

#stop hier de text file in
# filter deze van bvb creator accounts
# maak de database aan 
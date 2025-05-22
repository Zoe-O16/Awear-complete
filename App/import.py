import csv
import os
from flask import Flask, render_template, request
from models import *
from create import *
from sqlalchemy import and_, cast
from sqlalchemy.types import String


# Check for environment variable
if not os.getenv("DATABASE_URL"):
    raise RuntimeError("DATABASE_URL is not set")

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)

def main():
    with open("scraped_filtered.txt", mode="r", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)  # Skip header

        for item_webid, item_name, brand_name, material_name, percentage, term in reader:
            # Check if the brand exists and then create it
            brand = Brand.query.filter_by(brand_name=brand_name).first()
            if not brand:
                brand = Brand(brand_name=brand_name)
                db.session.add(brand)
                db.session.commit()

            item = Item.query.filter_by(item_name=item_name, item_webid=item_webid, brand=brand).first()
            # Check if the item exists and then create it
            if not item:
                item = Item(item_webid=item_webid, item_name=item_name, brand=brand)
                db.session.add(item)
                db.session.commit()

            material = Material.query.filter_by(material_name=material_name).first()
            # Check if the material exists and then create it
            if not material:
                material = Material(material_name=material_name)
                db.session.add(material)
                db.session.commit()


            # Handle percentage value errors being "None"
            try:
                if percentage and percentage.lower() != "none":
                    percentage_value = float(percentage)
                else:
                    percentage_value = None
            except ValueError:
                percentage_value = None
            
            # Check only first two digits for floating point precision
            if percentage_value is not None:
                digits = str(int(percentage_value))[:2]
            else:
                digits = "00"


            # Check if item_material row exists or add it
            #   Gebruik cast om het percentage ongeveer te vergelijken ivm flaoting point precision
            #   Gebruik filter ipv filter_by voor niet geheel equivalente vergelijkingen
            item_material = ItemMaterial.query.filter(
                and_(
                    ItemMaterial.item_id == item.item_id,
                    ItemMaterial.material_id == material.material_id,
                    ItemMaterial.material_term == term,
                    cast(ItemMaterial.material_percentage, String).like(f"{digits}%")
                )
            ).first()

            if not item_material:
                item_material = ItemMaterial(item_id=item.item_id, 
                material_id=material.material_id, 
                material_percentage=percentage_value, 
                material_term=term
                )
                db.session.add(item_material)
                db.session.commit()

        db.session.commit()
        print("Data import complete.")

if __name__ == "__main__":
    with app.app_context():
        main()
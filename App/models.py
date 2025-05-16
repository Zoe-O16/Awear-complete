from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import relationship

db = SQLAlchemy()

    
class Brand(db.Model):
    __tablename__ = "brands"
    
    # Saves brand id, name, amount of items analyzed, and a couple of scores based on the items table
    # Bestand maken wat: 
    #   Brands lijst importeerd
    #   Per brand het unieke aantal items telt
    #   Per brand het percentage gemixte materialen telt 
    #   Per brand het gemiddelde aantal materialen per item telt
    #   Per brand het percentage syntetische materialen telt
    brand_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String, nullable=False)  # unique = true toevoegen?
    items_analyzed = db.Column(db.Integer, nullable=False, default=0)

    mixed_fabrics_count = db.Column(db.Integer, nullable=False, default=0)
    materials_per_item_avg = db.Column(db.Float, nullable=False, default=0.0)
    synthetic_percentage = db.Column(db.Float, nullable=False, default=0.0)


    def __repr__(self):
        return f"<Brand {self.name}>"

class Item(db.Model):
    __tablename__ = "Items"

    # Saves item id, name, brand name, material percentage and material
    # Dit is van het bestand van dingen die ik gescraped heb
    item_id = db.Column(db.Integer, primary_key=True)
    item_name = db.Column(db.String, nullable=False)
    brand = db.Column(db.String, nullable=False)
    material_percentage = db.Column(db.Integer, nullable=False)
    material_name = db.Column(db.Integer, nullable=False)
    
    def __repr__(self):
        return f"<Item {self.name}>"
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import relationship

db = SQLAlchemy()

    
class Brand(db.Model):
    __tablename__ = "brands"

    brand_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    brand_name = db.Column(db.String, nullable=False, unique=True)

    items = db.relationship("Item", backref="brand", lazy=True)


    def __repr__(self):
        return f"<Brand {self.name}>"

class Item(db.Model):
    __tablename__ = "Items"


    item_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    item_webid = db.Column(db.String, unique=True)
    item_name = db.Column(db.String, nullable=False)
    
    # Connnect to the brand table
    brand_id = db.Column(db.Integer, db.ForeignKey("brands.brand_id"), nullable=False)
    brand_name = db.relationship("Brand", back_populates="items")

    # Many-to many relationship with materials
    item_materials = db.relationship("ItemMaterial", back_populates="item", cascade="all, delete-orphan")
    materials = db.relationship("Material", secondary="item_materials", back_populates="items")


    def __repr__(self):
        return f"<Item {self.name}>"
    

class Material(db.Model):
    __tablename__ = "Materials"

    material_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    material_name = db.Column(db.String, nullable=False)

    item_materials = db.relationship("ItemMaterial", back_populates="material", cascade="all, delete-orphan")
    items = db.relationship("Item", secondary="item_materials", back_populates="materials")

    def __repr__(self):
        return f"<Material {self.name}>"
    
class ItemMaterial(db.Model):
    __tablename__ = "item_materials"

    item_id = db.Column(db.Integer, db.ForeignKey("items.item_id"), primary_key=True)
    material_id = db.Column(db.Integer, db.ForeignKey("materials.material_id"), primary_key=True)
    material_percentage = db.Column(db.Float, nullable=False)
    material_term = db.Column(db.String, nullable=False)


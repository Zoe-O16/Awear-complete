from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import relationship

db = SQLAlchemy()


class Brand(db.Model):
    __tablename__ = "brands"

    brand_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    brand_name = db.Column(db.String, nullable=False, unique=True)

    items = db.relationship("Item", backref="brand", lazy=True)

    def __repr__(self):
        return f"<Brand {self.brand_name}>"

class Item(db.Model):
    __tablename__ = "items"

    item_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    item_webid = db.Column(db.String, unique=True)
    item_name = db.Column(db.String, nullable=False)
    
    # Connnect to the brand table
    brand_id = db.Column(db.Integer, db.ForeignKey("brands.brand_id"), nullable=False)

    # Many-to many relationship with materials on ItemMaterial
    materials = db.relationship("Material", secondary="item_materials", back_populates="items")
    item_materials = db.relationship("ItemMaterial", back_populates="item", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<item {self.name}>"

class Material(db.Model):
    __tablename__ = "materials"

    material_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    material_name = db.Column(db.String, nullable=False)

    # Many-to-many relationship with items on item_materials
    items = db.relationship("Item", secondary="item_materials", back_populates="materials")
    item_materials = db.relationship("ItemMaterial", back_populates="material", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Material {self.name}>"

class ItemMaterial(db.Model):
    __tablename__ = "item_materials"

    # Needs its own primary key id in case of repeated combinations between item and material
    id = db.Column(db.Integer, primary_key=True)

    # Removed primary keys here 
    item_id = db.Column(db.Integer, db.ForeignKey('items.item_id'),  nullable=False)
    material_id = db.Column(db.Integer, db.ForeignKey("materials.material_id"), nullable=False)
    material_percentage = db.Column(db.Float)
    material_term = db.Column(db.String, nullable=False)

    # Many-to-many intersection between items and materials  
    item = db.relationship("Item", back_populates="item_materials")
    material = db.relationship("Material", back_populates="item_materials")
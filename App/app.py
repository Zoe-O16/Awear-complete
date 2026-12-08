import os

from flask import Flask, session, render_template, request, redirect, session, flash, url_for
from sqlalchemy import create_engine, or_, func
from sqlalchemy.orm import scoped_session, sessionmaker
from models import db, Item, Brand, Material, ItemMaterial
from models import *
from scores import *


app = Flask(__name__)

# Use DATABASE_URL if set (e.g. PostgreSQL), otherwise the bundled SQLite file
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///" + os.path.join(os.path.dirname(os.path.abspath(__file__)), "awear.db"))

app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE_URL
# End session when browser is closed
app.config["SESSION_PERMANENT"] = False 
db.init_app(app)



def get_brands():
    """Brands that have data in the database (sorted)"""
    return [b.brand_name for b in Brand.query.order_by(Brand.brand_name).all()]

@app.route("/")
def index():
    brand_list = get_brands()
    return render_template("index.html", brand_list=brand_list)

@app.route("/search", methods=["GET", "POST"])
def search():
    """
    Allows the user to select a brand and gets scores for this brand
    """
    brand_list = get_brands()

    # POST method
    print("Search route hit")
    if request.method == "POST":
        brand = request.form.get("brand")
        if brand:
            brand = brand.lower()

        if brand not in brand_list:
            # Return if the brand is invalid for speed
            return render_template(
                "search.html",
                scores=None,
                brands=brand_list,
                most_used=[],
            )

        # Create a Scores object
        scores = Scores(brand)
    

        # Pass scores on
        return render_template(
            "search.html",
            selected_brand=brand,
            scores=scores,
            brands=brand_list,
        )
    
    # GET method: /search?brand=nike shows that brand directly
    brand = (request.args.get("brand") or "").lower()
    if brand in brand_list:
        return render_template("search.html", selected_brand=brand, scores=Scores(brand), brands=brand_list)

    return render_template(
    "search.html",
    scores=None,
    brands=brand_list
)

@app.route("/compare", methods=["GET", "POST"])
def compare():
    """
    allows the user to compare a second brand next to a first one
    """
    brand_list = get_brands()

    # Same as search() but with double the values
    if request.method == "POST":
        brand1 = request.form.get("brand1")
        brand2 = request.form.get("brand2")

        # Get all scores for brand 1 & 2
        scores1 = scores2 = None
        if brand1:
            scores1 = Scores(brand1)
        if brand2:
            scores2 = Scores(brand2)

        # Pass all variables into compare.html
        return render_template(
            "compare.html",
            brand1=brand1,
            brand2=brand2,
            brands=brand_list,
            scores1=scores1,
            scores2=scores2
        )

    # GET request - passes the first brand from search
    brand1 = request.args.get("brand1")
    print("brand1 received:", brand1)
    scores1 = None
    if brand1:
        scores1 = Scores(brand1)


    brand2 = None
    scores2 = None

    return render_template(
        "compare.html",
        brand1=brand1,
        brand2=brand2,
        scores1=scores1,
        scores2=scores2,
        brands=brand_list,
    )

@app.route("/about")
def about():
    """goes to about page"""
    return render_template("about.html")

@app.route("/find", methods=["GET", "POST"])
def find_brands():
    """
    find brands with low synthetic count etc etc
    filter for all scores
    """
    brand_list = get_brands()

    #allow to select syntetic percentage from dropdown: 10,20,30,40% etc
    #allow to select avg. materials (rounded) from dropdown: 0,1,2,3,4+
    #allow to select most used material from dropdown
    #allow to select overall rating (string) from dropdown
    #push button

    qualified_brands = []
    all_materials = get_all_materials()
    error_message = None

    if request.method == "POST":
        selected_synthetic = request.form.get("synthetic_percentage")
        selected_mixed = request.form.get("average_materials_per_item")
        selected_rating = request.form.get("rating")
        selected_most_used = request.form.get("most_used_material")

        print("Form Data:")
        print("synthetic:", selected_synthetic)
        print("mixed:", selected_mixed)
        print("rating:", selected_rating)
        print("most used:", selected_most_used)
    
        for brand in brand_list:
            scores = Scores(brand)

            print("Checking brand:", brand)
            print("Scores:", scores.subscore_synthetic, scores.subscore_mixed, scores.rating, scores.most_used)

            # All are True in case nothing is filled in
            synthetic_ok = True
            mixed_ok = True
            rating_ok = True
            most_used_ok = True

            # Skip brands without data (e.g. listed in brands.txt but not scraped yet)
            if not scores.most_used:
                continue
            first_material = scores.most_used[0][0]

            # Gebruik truth values om te kieken
            if selected_synthetic:
                try:
                    synthetic_ok = scores.subscore_synthetic <= float(selected_synthetic)
                except:
                    synthetic_ok = False
            
            if selected_mixed:
                try:
                    mixed_ok = scores.subscore_mixed <= int(selected_mixed)
                except:
                    mixed_ok = False

            if selected_rating:
                rating_ok = (scores.rating == selected_rating)

            # Check the first most used material
            if selected_most_used:
                if selected_most_used.lower() not in all_materials:
                    error_message = "Please insert a valid material"
                    most_used_ok = False
                else:
                    most_used_ok = (first_material.lower() == selected_most_used.lower())

            # Add brand if all conditions met
            if synthetic_ok and mixed_ok and rating_ok and most_used_ok:
                qualified_brands.append(scores)
            print("Conditions:", synthetic_ok, mixed_ok, rating_ok, most_used_ok)

        qualified_brands.sort(key=lambda sc: sc.score, reverse=True)
        return render_template(
            "find.html",
            brands=qualified_brands,
            filtered=True,
            all_materials=all_materials,
            error_message=error_message,
            selected_synthetic=selected_synthetic,
            selected_mixed=selected_mixed,
            selected_rating=selected_rating,
            selected_most_used=selected_most_used,
        )

    # GET request: show every brand, best score first
    all_scores = sorted((Scores(b) for b in brand_list), key=lambda sc: sc.score, reverse=True)
    return render_template(
        "find.html",
        brands=all_scores,
        all_materials=all_materials,
        filtered=False,
        )
    

class Scores:
    def __init__(self, brand):
        self.brand = brand
        self.score = get_overall_score(brand)
        self.rating = rate_overall_score(self.score)
        self.subscore_synthetic = get_synthetic_score(brand)
        self.subscore_mixed = get_mixed_material_score(brand)
        self.most_used = get_most_used_materials(brand)
        self.breakdown = get_material_breakdown(brand)
        self.item_count = get_item_count(brand)
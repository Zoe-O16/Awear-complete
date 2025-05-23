import os

from flask import Flask, session, render_template, request, redirect, session, flash, url_for
from flask_session import Session
from sqlalchemy import create_engine, or_, func
from sqlalchemy.orm import scoped_session, sessionmaker
from models import db, Item, Brand, Material, ItemMaterial
import requests
from helpers import get_brands
from models import *
from scores import *


app = Flask(__name__)

# Check for environment variable
if not os.getenv("DATABASE_URL"):
    raise RuntimeError("DATABASE_URL is not set")

app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
# End session when browser is closed
app.config["SESSION_PERMANENT"] = False 
db.init_app(app)

# Configure session to use filesystem
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"

Session(app)

@app.route("/")
def index():
    return render_template("index.html")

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

        # Create a Scores object
        scores = Scores(brand)

        # Pass scores on
        return render_template(
            "search.html",
            selected_brand=brand,
            scores=scores,
            brands=brand_list
        )
    
    # GET method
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
    # Passes the first brand from search
    brand1 = request.args.get("brand1")
    brand_list = get_brands()

    # Same as search() but with double the values
    if request.method == "POST":
        brand1 = request.form.get("brand1")
        brand2 = request.form.get("brand2")

        # Get all scores for brand 1 & 2
        scores1 = Scores(brand1)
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

    # GET request: render the form with brand1 prefilled
    return render_template(
        "compare.html",
        brand1=brand1,
        scores1=None,
        scores2=None,
        brand2=None,
        brands=brand_list,
    )


@app.route("/about")
def about():
    """goes to about page"""
    return render_template("about.html")

@app.route("/find")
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

    if request.method == "POST":
        selected_synthetic = request.form.get("synthetic percentage")
        selected_mixed = request.form.get("average materials per item")
        selected_rating = request.form.get("rating")
        selected_most_used = request.form.get("most used material")
    
        for brand in brand_list:
            scores = Scores(brand)

            # Hier klopt natuurlijk geen bal van maar goed
            # eerlijk als de logica hiervan klopt is deze wel klaar
            if selected_synthetic != None and selected_synthetic == scores.subscore_synthetic:
                qualified_brands.append(brand)
            
            if selected_mixed != None and selected_mixed == scores.subscore_mixed:
                qualified_brands.append(brand)

            if selected_rating != None and selected_rating == scores.rating:
                qualified_brands.append(brand)

            if selected_most_used != None and selected_most_used == scores.most_used:
                qualified_brands.append(brand)

        return render_template(
        "find.html",
        brands=qualified_brands
        )
        # en dan voor ieder merk een link naar search met die input als ik tijd heb

    # GET request
    return render_template(
        "find.html",
        brands=qualified_brands
        )
    

class Scores:
    def __init__(self, brand):
        self.brand = brand
        self.score = get_overall_score(brand)
        self.rating = rate_overall_score(self.score)
        self.subscore_synthetic = get_synthetic_score(brand)
        self.subscore_mixed = get_mixed_material_score(brand)
        self.most_used = get_most_used_materials(brand)
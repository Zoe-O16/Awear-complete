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

        # Get all scores for the searched brand
        score = get_overall_score(brand)
        rating = rate_overall_score()
        subscore_synthetic = get_synthetic_score(brand)
        subscore_mixed = get_mixed_material_score(brand)
        most_used = get_most_used_materials(brand)

        # Return scores
        return render_template(
            "search.html", 
            selected_brand=brand, 
            score=score,
            subscore_synthetic=subscore_synthetic,
            subscore_mixed=subscore_mixed,
            most_used=most_used,
            rating=rating,
            brands=brand_list)
    
    # GET method
    return render_template(
        "search.html",
        score=None, 
        subscore_synthetic=None,
        subscore_mixed=None,
        most_used=most_used,
        brands=sorted(brand_list))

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
        score1 = get_overall_score(brand1)
        rating1 = rate_overall_score(brand1)
        subscore_synthetic1 = get_synthetic_score(brand1)
        subscore_mixed1 = get_mixed_material_score(brand1)
        most_used1 = get_most_used_materials(brand1)


        score2 = get_overall_score(brand2)
        rating2 = rate_overall_score(brand2)
        subscore_synthetic2 = get_synthetic_score(brand2)
        subscore_mixed2 = get_mixed_material_score(brand2)
        most_used2 = get_most_used_materials(brand2)

        # Pass all variables into compare.html
        return render_template(
            "compare.html",
            brand1=brand1,
            brand2=brand2,
            score1=score1,
            score2=score2,
            rating1=rating1,
            rating2=rating2,
            brands=brand_list,
            subscore_synthetic1=subscore_synthetic1,
            subscore_mixed1=subscore_mixed1,
            most_used1=most_used1,
            subscore_synthetic2=subscore_synthetic2,
            subscore_mixed2=subscore_mixed2,
            most_used2=most_used2,
        )

    # GET request: render the form with brand1 prefilled
    return render_template(
        "compare.html",
        brand1=brand1,
        brand2=None,
        brands=brand_list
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
            score = get_overall_score(brand)
            rating = rate_overall_score()
            subscore_synthetic = get_synthetic_score(brand)
            subscore_mixed = get_mixed_material_score(brand)
            most_used = get_most_used_materials(brand)

            # Hier klopt natuurlijk geen bal van maar goed
            # eerlijk als de logica hiervan klopt is deze wel klaar
            if selected_synthetic != None and selected_synthetic == subscore_synthetic:
                qualified_brands.append(brand)
            
            if selected_mixed != None and selected_mixed == subscore_mixed:
                qualified_brands.append(brand)

            if selected_rating != None and selected_rating == rating:
                qualified_brands.append(brand)

            if selected_most_used != None and selected_most_used == most_used:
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
    

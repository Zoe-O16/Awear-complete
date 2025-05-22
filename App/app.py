import os

from flask import Flask, session, render_template, request, redirect, session, flash, url_for
from flask_session import Session
from sqlalchemy import create_engine, or_, func
from sqlalchemy.orm import scoped_session, sessionmaker
from models import db, Item, Brand, Material, ItemMaterial
import requests
from helpers import get_brands

from models import *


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
    Search for a brand and shows a sustainability score
    Allows you to type in and search from a drop down menu of brands
    brands are listen in brands.txt
    function get_brands() returns a set of them
    """

    # POST method
    print("Search route hit")
    if request.method == "POST":
        brand = request.form.get("brand")
        print("user searched", brand)

        # Get all scores for the searched brand
        score = get_overall_score
        subscore_synthetic = get_synthetic_score
        subscore_mixed = get_mixed_material_score
        brand_list = get_brand_info()

        # Return scores
        return render_template(
            "search.html", 
            selected_brand=brand, 
            score=score,
            subscore_synthetic=subscore_synthetic,
            subscore_mixed=subscore_mixed, 
            brands=brand_list)
    
    # GET method
    return render_template(
        "search.html", 
        score=None, 
        subscore_synthetic=None ,
        subscore_mixed=None, 
        brands=brand_list)
    # Say "please insert a brand"


def get_brand_info():
    """
    Displays some text about the brand
    """
    return sorted(get_brands())

def get_overall_score():
    """
    Should query database and calculate a score
    This score should be displayed in graphs on the screen
    score is based on:
        the synthetic score (100& corresponds to a 0, 0% corresponds to a 10)
        the mixed material score (0 corresponds to a 10, anything over 4 corresponds to a 0)

    """
    # get the overall score 
    #Score op basis van 
    #   hoeveelheid natuurlijke vs. synthetische materialen (eigenlijk moeten hier percenategs bij in de scraper dan)
    #       categorizes which is synthetic and which one is not
    #   de hoeveelheid materialen per item gemiddeld
    #   alle materialen in het algemeen met een waarde per merk
    #   zoek online naar score voor bepaalde materialen
    #dit moet dan geanalyseerd worden op basis van hoeveelheid items die gechecked zijn


    score = 1
    return score

def get_synthetic_score():
    """
    Checks the percental use of synthetics over non-synthetics of a brand
    its synthetic if its not in "natural_fibers.txt"
    If an item contains more than 100% it should be divided (eg. 200% should be divided in 2, 300% in 3 etc)
    should return a percentage
    """
    score = 1
    return score
    # if an item AD121A1JH-Q11 has another color, only the last 3 symbols would change
    # so different items with the same 9 symbols should only be counted once --> maybe put this as a filter still

    
def get_mixed_material_score():
    """
    gets the average amount of synthetics mixed in per brand (e.g. cotton and elastane on 1 item = 2 materials). 
    material is synthetic if not in natural_fibers.txt
    Should return the average amount of materials per item
    If the materials are only natural fibers
    """
    score = 1
    return score
    # if an item AD121A1JH-Q11 has another color, only the last 3 symbols would change
    # so different items with the same 9 symbols should only be counted once 



def compare():
    """
    allows the user to compare two brands next to each other
    """
    

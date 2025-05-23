from models import db, Item, Material, ItemMaterial, Brand

def get_overall_score(brand_name):
    """
    Queries the database and calculates a score based on material usage
    """
    synthetic_score = get_synthetic_score(brand_name) / 10
    mixed_score = get_mixed_material_score(brand_name) 

    # eigenlijk al niet meer te recyclen met meer dan 1 materiaal
    if mixed_score == 0:
        mixed_score_adjusted = 10
    elif mixed_score == 1:
        mixed_score_adjusted = 5
    elif mixed_score >= 2:
        mixed_score_adjusted = 0

    # Example weightings; adjust as needed
    overall = round((synthetic_score * 0.5 + mixed_score_adjusted * 0.5), 2)

    return overall

def rate_overall_score():
    score = get_overall_score()

    ratings = ["poor", "underwhelming", "good", "great"]

    if score < 2.5:
        rating = ratings[0]
    elif 2.5 <= score <= 5:
        rating = ratings[1]
    elif 5 < score <= 7.5:
        rating = ratings[2]
    elif 7.5 < score <= 10:
        rating = ratings[3]
    else:
        rating = "unknown"

    return rating

def get_synthetic_score(brand_name):
    """
    Checks the percental use of synthetics over non-synthetics of a brand
    If an item contains more than 100% it should be divided (eg. 200% should be divided in 2, 300% in 3 etc)
    should return a percentage
    """
    # Rest is syntetisch vezel of syntethisch processed
    natural_fibers = {"katoen", "linnen", "wol"}

    brand = Brand.query.filter_by(brand_name=brand_name).first()
    if not brand:
        return 0

    total_synthetic = 0
    total_materials = 0

    for item in brand.items:
    
        return None
    


def get_mixed_material_score(brand_name):
    """
    gets the average amount of synthetics mixed in per brand (e.g. cotton and elastane on 1 item = 2 materials). 
    material is synthetic if not in natural_fibers.txt
    Should return the average amount of materials per item
    If the materials are only natural fibers
    """
    brand = Brand.query.filter_by(brand_name=brand_name).first()
    if not brand:
        return 0

    total_material_counts = 0
    
    return None

def get_most_used_materials(brand_name):
    """
    Returns the top 3 most used materials + percentages for a brand
    """

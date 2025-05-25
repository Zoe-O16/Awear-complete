from models import db, Item, Material, ItemMaterial, Brand
from sqlalchemy import func

NATURAL_FIBERS = {"katoen", "linnen", "wol", "zijde"}

# zorg ervoor dat ie met .2 digits returned

def get_overall_score(brand_name):
    """
    Queries the database and calculates a score based on material usage
    """
    synthetic_score = get_synthetic_score(brand_name) / 10
    mixed_score = get_mixed_material_score(brand_name)

    # Can't be recycled after having a blend of 2 synthetic materials or more, continuous score
    mixed_score_adjusted = max(0, 10 - 2.5 * mixed_score)

    # Adjusts for factors
    overall = round((synthetic_score * 0.5 + mixed_score_adjusted * 0.5), 2)

    return overall

def rate_overall_score(score):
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

    brand = Brand.query.filter_by(brand_name=brand_name).first()
    if not brand:
        return 0.0

    total_synthetic = 0.0
    total_materials = 0.0
    
    for item in brand.items:
        
        # Process each material in the item
        for item_material in item.item_materials:
            if item_material.material and item_material.material_percentage:
                material_name = item_material.material.material_name.lower()
                
                # Add to synthetic
                if material_name not in NATURAL_FIBERS:
                    total_synthetic += item_material.material_percentage
                
                # Add to total materials
                total_materials += item_material.material_percentage

    # Avoid division by zero
    if total_materials == 0:
        return 0.0

    # Calculate ratio
    synthetic_ratio = total_synthetic / total_materials

    return round(synthetic_ratio, 2)

def get_mixed_material_score(brand_name):
    """
    Gets the average amount of mixed synthetics per brand
    """

    brand = Brand.query.filter_by(brand_name=brand_name).first()
    if not brand:
        return 0

    synthetic_material_count = 0
    item_counted = set()

    #avg amount of synthetics mixed in
    for item in brand.items:
        item_counted.add(item)
        if len(item.item_materials) > 1:
            for im in item.item_materials:
                material_name = im.material.material_name.lower()
                if material_name not in NATURAL_FIBERS:
                    synthetic_material_count += 1

    if len(item_counted) == 0:
        return 0

    avg_mixed_synthetics = synthetic_material_count / len(item_counted)
    
    return round(avg_mixed_synthetics, 2)

def get_most_used_materials(brand_name):
    """
    Returns the top 3 most used materials + percentages for a brand
    """
    items = Item.query.join(Brand).filter(Brand.brand_name == brand_name).all()
    total_items = len(items)
    if total_items == 0:
        return []

    material_totals = {}

    # Get material percentages and put as value fro material names
    for item in items:
        seen = set()
        for item_material in item.item_materials:
            if item_material.material_percentage:
                name = item_material.material.material_name
                if name not in seen:
                    if name in material_totals:
                        material_totals[name] += 1
                    else:
                        material_totals[name] = 1
                    seen.add(name)

    if not material_totals:
        return []

    # Convert counts to percentage
    for name in material_totals:
        material_totals[name] = round((material_totals[name] / total_items) * 100, 2)

    # Sort and return top 3
    sorted_materials = sorted(material_totals.items(), key=lambda v: v[1], reverse=True)
    top_3 = sorted_materials[:3]

    return top_3

def get_all_materials():
    """
    Retrieves all unique material names
    """
    material_objects = Material.query.all()
    material_names = set()

    for material in material_objects:
        material_names.add(material.material_name.lower())

    return material_names
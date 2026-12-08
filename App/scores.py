from models import db, Item, Material, ItemMaterial, Brand
from sqlalchemy import func

NATURAL_FIBERS = {"katoen", "linnen", "wol", "zijde"}

def get_overall_score(brand_name):
    """
    Queries the database and calculates a score based on material usage
    """
    synthetic_score = (100 - get_synthetic_score(brand_name)) / 10
    mixed_score = get_mixed_material_score(brand_name)

    # Can't be recycled after having a blend of 2 synthetic materials or more, continuous score
    mixed_score_adjusted = max(0, 10 - 2.5 * mixed_score)

    # Adjusts for factors
    overall = round((synthetic_score * 0.5 + mixed_score_adjusted * 0.5), 2)

    return overall

def rate_overall_score(score):
    ratings = ["very poor", "poor", "moderate", "good", "excellent"]

    if score < 2:
        rating = ratings[0]
    elif 2 <= score < 4:
        rating = ratings[1]
    elif 4 <= score < 6:
        rating = ratings[2]
    elif 6 <= score < 8:
        rating = ratings[3]
    elif 8 <= score <= 10:
        rating = ratings[4]
    else:
        rating = "unknown"

    return rating


def get_synthetic_score(brand_name):
    """
    Checks the percental use of synthetics over all items of a brand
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
    synthetic_ratio = (total_synthetic / total_materials) * 100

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

def get_material_breakdown(brand_name, top=5):
    """
    Share of each material in all fabric used by a brand (for the pie chart).
    Returns [(material, percentage, is_natural)], the top materials plus "other"
    """
    totals = {}
    items = Item.query.join(Brand).filter(Brand.brand_name == brand_name).all()
    for item in items:
        for item_material in item.item_materials:
            if item_material.material and item_material.material_percentage:
                name = item_material.material.material_name.lower()
                totals[name] = totals.get(name, 0) + item_material.material_percentage

    total = sum(totals.values())
    if total == 0:
        return []

    ranked = sorted(totals.items(), key=lambda v: v[1], reverse=True)
    breakdown = [(name, round(value / total * 100, 1), name in NATURAL_FIBERS) for name, value in ranked[:top]]

    rest = sum(value for _, value in ranked[top:])
    if rest:
        breakdown.append(("other", round(rest / total * 100, 1), None))
    return breakdown


def get_item_count(brand_name):
    """Number of products the scores are based on"""
    return Item.query.join(Brand).filter(Brand.brand_name == brand_name).count()

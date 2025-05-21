from helpers import get_brands


"""
filter door databases
"""


def filter_links():
    """Remove all non-item links"""

    brands = get_brands()
    
    for brand in brands: 
        filtered_urls = []
        print("brand found")
        filename = f"urls_{brand}.txt"

        with open(filename, "r", encoding="utf-8") as brand_file:
            # lines = brand_file.readlines()
            print("file opened")
            for line in brand_file:
                line = line.strip()
                if f"{brand}" in line:
                    filtered_urls.append(line + "\n")
                    print("line added")

        with open(filename, "w", encoding="utf-8") as brand_file:
                brand_file.writelines(filtered_urls)
        
        print(f"Filtered {len(filtered_urls)} links for {brand}")

def filter_materials():
    """
    filter out non-materials
    """

def filter_item_materials():
    """
    Filter the item-materials table
    """
    #filter terms die geen percentages bevatten"

def filter_items():
    """
    Filter the items table
    """
if __name__ == "__main__":
    filter_links()
    
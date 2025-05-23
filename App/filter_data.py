from helpers import get_brands

def filter_links():
    """Remove all non-item links"""

    brands = get_brands()
    
    for brand in brands: 
        filtered_urls = []
        print("brand found")
        filename = f"urls_{brand}.txt"

        # Open the file 
        with open(filename, "r", encoding="utf-8") as brand_file:
            for line in brand_file:
                line = line.strip()
                # Check if brand is in the url and add it to the filtered urls
                if f"{brand}" in line:
                    filtered_urls.append(line + "\n")
                    print("line added")

        with open(filename, "w", encoding="utf-8") as brand_file:
                brand_file.writelines(filtered_urls)
        
        print(f"Filtered {len(filtered_urls)} links for {brand}")

def filter_scraped_file():
    """
    filter the raw scraped data: drop lines not indicating material percentages
    """
    item_data = {}

    # Open the file
    with open("scraped.txt", "r", encoding="utf-8") as file:
        header = file.readline()  # Skip the header


        for line in file:
            parts = line.strip().split(",")
            # In case not all data is saved
            if len(parts) < 6:
                continue

            # Check for the item_id and the percentage
            item_id = parts[0].strip()
            percentage = parts[4].strip()
            material_term = parts[5].strip()

            # don't keep the line in case of none values
            if (
                not item_id
                or not percentage
                or not material_term
                or item_id.strip().lower() == "none"
                or percentage.strip().lower() == "none"
                or material_term.strip().lower() == "none"
            ):
                continue

                
            percentage_float = float(percentage)
            
            # Append the item to item data
            if item_id not in item_data:
                item_data[item_id] = []

            item_data[item_id].append((material_term, percentage_float, parts))

    filtered_lines = adjust_percentages(item_data, header)
    
    with open("scraped_filtered.txt", "w", encoding="utf-8") as file:
        file.writelines(filtered_lines)

    print("Filtered to scraped_filtered.txt.")

def adjust_percentages(item_data, header):

    filtered_lines = []
    filtered_lines.append(header)

    for item_id, materials in item_data.items():
    # Collect all terms per item
        terms = []
        for material in materials:
            term = material[0]
            terms.append(term)

        # Get the count of unique terms
        term_count = len(set(terms))

        # Process all material entries
        for material in materials:
            term = material[0]
            original_percentage = material[1]
            parts = material[2]

            if term_count > 1:
                adjusted_percentage = original_percentage / term_count
                adjusted_percentage = round(adjusted_percentage, 2)
                parts[4] = f"{adjusted_percentage}"
            else:
                parts[4] = f"{original_percentage}"

            line = ",".join(parts) + "\n"
            filtered_lines.append(line)


    return filtered_lines
    


if __name__ == "__main__":
    filter_scraped_file()
    
    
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
    filtered_lines = []

    # Open the file
    with open("scraped.txt", "r", encoding="utf-8") as file:
        header = file.readline()  # Skip the header
        filtered_lines.append(header)


        for line in file:
            parts = line.strip().split(",")
            # In case not all data is saved
            if len(parts) < 6:
                continue

            # Check for the item_id and the percentage
            item_id = parts[0].strip()
            percentage = parts[4].strip()
            print(f"percentage: '{percentage}'")

            # If the item id or the percantage is not "None", keep the line
            if (item_id and percentage) and (item_id and percentage.strip().lower() != "none"):
                filtered_lines.append(line)

    with open("scraped_filtered.txt", "w", encoding="utf-8") as file:
        file.writelines(filtered_lines)

if __name__ == "__main__":
    filter_scraped_file()
    
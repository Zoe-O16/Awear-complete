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


if __name__ == "__main__":
    filter_links()
    
    
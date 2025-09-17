
#pip install requests
# You first need to install "requests" in your terminal.

import requests
import os
from urllib.parse import urlparse

def main():
    print("Welcome to Gideon's Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Asking user for image URL
    url = input("Please enter the image URL: ")
    
    try:
        # 1. Making sure folder exists
        os.makedirs("Fetched_Images", exist_ok=True)
        
        # 2. Download image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Stops if bad status code
        
        # 3. Extracting filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        if not filename:  # if no filename in URL
            filename = "downloaded_image.jpg"
        
        # 4. Saving image
        filepath = os.path.join("Fetched_Images", filename)
        with open(filepath, "wb") as f:
            f.write(response.content)
        
        # 5. Printing success message
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.")
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

if __name__ == "__main__":
    main()

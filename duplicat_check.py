

#This works for single URL input

import requests
import os
from urllib.parse import urlparse

def main():
    print("Ubuntu Image Fetcher (No Duplicates)")
    print("Enter an image URL:\n")
    
    url = input("Please enter the image URL: ")
    
    try:
        os.makedirs("Fetched_Images", exist_ok=True)
        
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = "downloaded_image.jpg"
        
        filepath = os.path.join("Fetched_Images", filename)
        
        # Duplicate check
        if os.path.exists(filepath):
            print(f"✗ Skipped: {filename} already exists in Fetched_Images.")
        else:
            with open(filepath, "wb") as f:
                f.write(response.content)
            
            print(f"✓ Fetched: {filename}")
            print(f"✓ Image saved to {filepath}")
        
        print("\nConnection strengthened. Community enriched.")
    
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

if __name__ == "__main__":
    main()

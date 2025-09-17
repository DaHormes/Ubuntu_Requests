

import requests
import os
from urllib.parse import urlparse

def main():
    print("Ubuntu Image Fetcher (Multiple URLs)")
    print("Enter image URLs separated by spaces:\n")
    
    # User enters multiple URLs (space separated)
    urls = input("Please enter image URLs: ").split()
    
    # Make folder if it doesn’t exist
    os.makedirs("Fetched_Images", exist_ok=True)
    
    for url in urls:
        try:
            # Download image
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            # Extract filename
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            if not filename:
                filename = "downloaded_image.jpg"
            
            filepath = os.path.join("Fetched_Images", filename)
            
            # Save image
            with open(filepath, "wb") as f:
                f.write(response.content)
            
            print(f"✓ Fetched: {filename} → Saved to {filepath}")
        
        except requests.exceptions.RequestException as e:
            print(f"✗ Could not fetch {url} → {e}")
        except Exception as e:
            print(f"✗ An error occurred for {url} → {e}")
    
    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()



import requests
import os
from urllib.parse import urlparse

def main():
    print("Ubuntu Image Fetcher (Safe Mode)")
    print("Enter an image URL:\n")
    
    url = input("Please enter the image URL: ")
    
    try:
        os.makedirs("Fetched_Images", exist_ok=True)
        
        # Fetch headers first (HEAD request)
        head = requests.head(url, timeout=10)
        head.raise_for_status()
        
        # Check Content-Type
        content_type = head.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Not an image (Content-Type: {content_type})")
            return
        
        # Optional: Check file size limit (5 MB here)
        size = head.headers.get("Content-Length")
        if size and int(size) > 5 * 1024 * 1024:
            print("✗ File too large (over 5MB), skipping download.")
            return
        
        # Now download image safely
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path) or "downloaded_image.jpg"
        filepath = os.path.join("Fetched_Images", filename)
        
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

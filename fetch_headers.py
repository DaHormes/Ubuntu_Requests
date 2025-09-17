

import requests
import os
from urllib.parse import urlparse

def main():
    print("Ubuntu Image Fetcher (Header Check)")
    print("Enter an image URL:\n")
    
    url = input("Please enter the image URL: ")
    
    try:
        os.makedirs("Fetched_Images", exist_ok=True)
        
        # Fetch headers only
        head = requests.head(url, timeout=10)
        head.raise_for_status()
        
        # Important headers to check
        content_type = head.headers.get("Content-Type", "")
        content_length = head.headers.get("Content-Length", "Unknown")
        server = head.headers.get("Server", "Unknown")
        
        print("HTTP Headers:")
        print(f"  - Content-Type: {content_type}")
        print(f"  - Content-Length: {content_length}")
        print(f"  - Server: {server}")
        
        # Check that it's an image
        if not content_type.startswith("image/"):
            print("✗ This is not an image. Aborting.")
            return
        
        # Download the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path) or "downloaded_image.jpg"
        filepath = os.path.join("Fetched_Images", filename)
        
        with open(filepath, "wb") as f:
            f.write(response.content)
        
        print(f"\n✓ Fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.")
    
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

if __name__ == "__main__":
    main()


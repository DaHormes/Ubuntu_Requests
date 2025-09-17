

import requests
import os
from urllib.parse import urlparse

FETCH_DIR = "Fetched_Images"

def ensure_dir():
    os.makedirs(FETCH_DIR, exist_ok=True)

def get_filename_from_url(url):
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    return filename if filename else "downloaded_image.jpg"

def download_image(url):
    """Download a single image with safety checks + no duplicates"""
    try:
        ensure_dir()

        # ---- HEAD request (check headers first) ----
        head = requests.head(url, timeout=10)
        head.raise_for_status()

        content_type = head.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Not an image (Content-Type: {content_type})")
            return

        size = head.headers.get("Content-Length")
        if size and int(size) > 5 * 1024 * 1024:
            print("✗ File too large (>5MB). Skipping.")
            return

        # ---- Filename ----
        filename = get_filename_from_url(url)
        filepath = os.path.join(FETCH_DIR, filename)

        # ---- Duplicate check ----
        if os.path.exists(filepath):
            print(f"✗ Skipped: {filename} already exists.")
            return

        # ---- GET request (actual download) ----
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Fetched: {filename}\n✓ Saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ Error: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("Choose a mode:\n")
    print("1. Single URL")
    print("2. Multiple URLs")

    choice = input("\nEnter choice (1 or 2): ").strip()

    if choice == "1":
        url = input("Enter the image URL: ")
        download_image(url)
    elif choice == "2":
        urls = input("Enter image URLs (space separated): ").split()
        for url in urls:
            download_image(url)
    else:
        print("Invalid choice.")

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()

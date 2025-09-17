

**This is my submission for the PLP Python Week 6**  
**July 2025 Cohort VII**

## **PYTHON LIBRARIES ASSIGNMENT**


# 🌍 Ubuntu Image Fetcher (Ubuntu_Requests)

> **"I am because we are" – Ubuntu Philosophy**  
> This project embodies Ubuntu principles by connecting to the wider community of the internet, respectfully fetching shared resources, and organizing them for later appreciation.

---

## ⚡ Requirements

- Python 3.8+
- Install the `requests` library:
  ```bash
  pip install requests
  ```

All other libraries (`os`, `urllib.parse`) are part of Python's standard library.

## 🎯 Project Description

This project is a Python tool that downloads images from the internet into a local folder named `Fetched_Images`, while following Ubuntu principles:

- **Community**: Connects to the web and fetches shared resources
- **Respect**: Handles errors gracefully, without crashing
- **Sharing**: Saves and organizes images for later use
- **Practicality**: A useful tool for mindful downloading

## ✅ Evaluation Criteria (Assignment Alignment)

- Proper use of the `requests` library for fetching content
- Effective error handling for network issues
- Correct file management (directory creation, saving in binary mode)
- Clean, readable code with clear comments
- Faithfulness to Ubuntu principles: community, respect, sharing, practicality

## 📂 File Overview

### `image_fetcher.py` (Full Version ✅)

The all-in-one script, combining all features.

**Provides a menu with two modes:**
- Single URL → fetch one image
- Multiple URLs → fetch multiple images at once

**Built-in features:**
- Duplicate prevention
- Content-Type checks
- File size limit (5MB)
- Error handling and safe saving

*This script is the recommended entry point for testing the project.*

---

### Individual Function Files

Before the full version, I had first done each function individually:

#### 1. `single_url.py`
- Fetches one image from a user-provided URL and saves it into `Fetched_Images`
- Handles HTTP errors
- Generates a default filename if none exists

#### 2. `multiple_url.py`
- Fetches multiple images at once
- User provides space-separated URLs
- Each image is saved into `Fetched_Images`
- Errors for individual URLs do not stop the rest

#### 3. `duplicate_check.py`
- Prevents downloading duplicate images
- Checks if an image already exists in `Fetched_Images`
- Skips the download if a file with the same name is found

#### 4. `safe_precautions.py`
- Adds safety checks before downloading:
  - Confirms the URL is an image (Content-Type check)
  - Skips very large files (over 5MB)
  - Prevents unsafe or unnecessary downloads

#### 5. `fetch_headers.py`
- Displays important HTTP headers before downloading:
  - **Content-Type** → verifies the file is an image
  - **Content-Length** → shows file size in bytes
  - **Server** → identifies the hosting server
- Also aborts if the file is not an image

## 🔗 Test URLs

Here are some URLs used for testing (mix of images, non-images, and invalid cases):

### ✅ Image files:
- `https://www.dahormes.com/image/avatar1.png`
- `https://www.dahormes.com/image/falcus1.png`
- `https://www.dahormes.com/image/astro1.png`
- `https://www.dahormes.com/image/simpl3.png`
- `https://www.dahormes.com/image/digi1.png`

### ❌ Non-image files (should be skipped):
- `https://eduvoice.dahormes.com/VoxEd-Demo.mp4`
- `https://eduvoice.dahormes.com/VoxEd%20-%20Pitch.pdf`

### 🌐 General websites (not direct images):
- `https://www.dahormes.com/`
- `https://eduvoice.dahormes.com/`
- `https://voxed.dahormes.com/`

## 🚀 Example Run (Full Version)

```
Welcome to my Ubuntu Image Fetcher
Choose a mode:

1. Single URL
2. Multiple URLs

Enter choice (1 or 2): 2
Enter image URLs (space separated): https://www.dahormes.com/image/avatar1.png https://eduvoice.dahormes.com/VoxEd-Demo.mp4

✓ Fetched: avatar1.png
✓ Saved to Fetched_Images/avatar1.png
✗ Not an image (Content-Type: video/mp4)

Connection strengthened. Community enriched.
```

## 🧑‍🤝‍🧑 Ubuntu Principles in Action

- **Community**: Connects to the wider internet community to fetch resources
- **Respect**: Gracefully handles errors like broken links, wrong file types, or duplicates
- **Sharing**: Collects and organizes images in a structured folder for later use
- **Practicality**: Offers a real-world, usable tool while being beginner-friendly

---

*"Ubuntu Image Fetcher - Connecting communities through respectful resource sharing"*
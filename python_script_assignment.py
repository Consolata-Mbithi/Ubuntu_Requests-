import os
import requests
from urllib.parse import urlparse
import sys

def fetch_image():
    # Prompt user for URL
    url = input("Enter the image URL: ").strip()
    
    # Create directory for fetched images
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Fetch the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise error for bad status codes

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no filename in URL, generate one
        if not filename:
            filename = "downloaded_image.jpg"

        # Full path to save the image
        filepath = os.path.join(save_dir, filename)

        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✅ Image successfully saved to: {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"⚠️ Failed to fetch the image. Reason: {e}")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


if __name__ == "__main__":
    fetch_image()

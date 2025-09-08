# ubuntu_image_fetcher.py
# Ubuntu philosophy: "I am because we are"
# This script fetches one or multiple images from the web, saves them uniquely, and handles errors gracefully.

import requests
import os
from urllib.parse import urlparse


def get_unique_filename(directory, filename):
    """Generate a unique filename if file already exists."""
    base, ext = os.path.splitext(filename)
    counter = 1
    new_filename = filename

    while os.path.exists(os.path.join(directory, new_filename)):
        new_filename = f"{base}_{counter}{ext}"
        counter += 1

    return new_filename


def fetch_image(url):
    """Download and save a single image from the web."""
    try:
        # Create directory if it doesn’t exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch the image
        response = requests.get(url.strip(), timeout=10)
        response.raise_for_status()

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no filename in URL, assign default
        if not filename:
            filename = "downloaded_image.jpg"

        # Ensure unique filename
        filename = get_unique_filename("Fetched_Images", filename)
        filepath = os.path.join("Fetched_Images", filename)

        # Save the image
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred for {url}: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Get one or multiple URLs from the user
    urls = input("Please enter one or more image URLs (separated by commas): ")

    # Split into a list and process each
    url_list = urls.split(",")
    for url in url_list:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()

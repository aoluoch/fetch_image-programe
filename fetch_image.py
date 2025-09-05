import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    # 🌍 Community: Connect to the web
    url = input("Enter the URL of the image you want to fetch: ").strip()

    try:
        # 📡 Respect: Try fetching the resource
        response = requests.get(url, stream=True, timeout=10)
        response.raise_for_status()  # raises HTTPError if the status != 200

        # 📂 Practicality: Create directory if it doesn't exist
        save_dir = "Fetched_Images"
        os.makedirs(save_dir, exist_ok=True)

        # 🔍 Try extracting filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If filename not valid, generate one
        if not filename or "." not in filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        save_path = os.path.join(save_dir, filename)

        # 💾 Sharing: Save image in binary mode
        with open(save_path, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f"✅ Image saved successfully as {save_path}")

    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP Error: {e}")
    except requests.exceptions.RequestException as e:
        print(f"❌ Request failed: {e}")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()

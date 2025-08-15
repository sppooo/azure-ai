import os
import requests
from io import BytesIO
from PIL import Image, ImageDraw
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

AZURE_ENDPOINT = os.getenv("AZURE_ENDPOINT")
AZURE_KEY = os.getenv("AZURE_KEY")

def detect_objects(image_data):
    """
    Send image data to Azure Computer Vision API for object detection.
    Returns JSON response with detection results.
    """
    url = f"{AZURE_ENDPOINT}/vision/v3.2/detect"
    headers = {
        "Ocp-Apim-Subscription-Key": AZURE_KEY,
        "Content-Type": "application/octet-stream"
    }
    response = requests.post(url, headers=headers, data=image_data)
    response.raise_for_status()
    return response.json()

def load_image(source):
    """
    Load image from local file or URL. Returns image bytes.
    """
    if source.startswith('http://') or source.startswith('https://'):
        resp = requests.get(source)
        resp.raise_for_status()
        image_data = resp.content
    else:
        with open(source, 'rb') as f:
            image_data = f.read()
    return image_data

def draw_bounding_boxes(image_data, detections, output_path="output.jpg"):
    """
    Draw bounding boxes, labels, and confidence scores on the image.
    Save result to output_path.
    """
    image = Image.open(BytesIO(image_data)).convert("RGB")
    draw = ImageDraw.Draw(image)
    for obj in detections.get('objects', []):
        rect = obj['rectangle']
        left, top, width, height = rect['x'], rect['y'], rect['w'], rect['h']
        label = obj['object']
        confidence = obj['confidence']
        box = [left, top, left + width, top + height]
        draw.rectangle(box, outline="red", width=2)
        caption = f"{label}: {confidence:.2f}"
        draw.text((left, top-10), caption, fill="red")
    image.save(output_path)
    print(f"Output saved to {output_path}")

def main():
    print("Azure Image Detection Demo")
    source = input("Enter image file path or image URL: ").strip()
    image_data = load_image(source)
    print("Detecting objects...")
    result = detect_objects(image_data)
    print("Detection results:")
    for obj in result.get('objects', []):
        print(f"- {obj['object']} (Confidence: {obj['confidence']:.2f}) Box: {obj['rectangle']}")
    draw_bounding_boxes(image_data, result)

if __name__ == "__main__":
    main()
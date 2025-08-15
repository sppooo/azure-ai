# Azure AI Image Detection Project

Detect and classify objects in images using Microsoft Azure Computer Vision API.  
Outputs bounding boxes, labels, and confidence scores on uploaded images.

## Features

- **Azure Computer Vision integration:** Use REST API to detect objects.
- **Local file & URL input:** Upload an image or give an image URL.
- **Formatted output:** Draw bounding boxes, labels, confidence scores.
- **Easy setup:** Environment variables for authentication.
- **Python CLI:** Simple command-line interface.

## Prerequisites

1. **Azure Subscription**  
   Create a [Cognitive Services resource](https://portal.azure.com/) (Computer Vision).

2. **Get API Key & Endpoint**  
   - Go to your Azure resource.
   - Find "Keys and Endpoint" in the resource menu.
   - Copy a key and the endpoint URL.

3. **Local Environment**  
   - Python 3.7+
   - [pip](https://pip.pypa.io/en/stable/)

## Setup Steps

1. **Clone this repo**

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure credentials**
   - Copy `.env.example` to `.env`
   - Put your Azure key and endpoint in `.env`

4. **Run the CLI**
   ```bash
   python main.py
   ```
   - Enter a local image file path or image URL when prompted.
   - Detection result, annotated image (`output.jpg`) will be saved.

## Dependencies

- `requests`
- `python-dotenv`
- `Pillow`

Install with:
```bash
pip install requests python-dotenv Pillow
```

## Example

```bash
python main.py
# Enter image file path or URL:
# > test.jpg
# Output saved to output.jpg
```

## Notes

- This code uses Azure Computer Vision's `/detect` endpoint.
- For Custom Vision, the API endpoint and authentication may differ.
- For more advanced scenarios, explore [Azure Custom Vision](https://customvision.ai/).

## References

- [Azure Computer Vision API docs](https://learn.microsoft.com/en-us/azure/cognitive-services/computer-vision/)
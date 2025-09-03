# Select-Template Endpoint Updates

## Overview
The `/select-template/` endpoint has been updated to accept text data directly and public image URLs instead of file uploads.

## Changes Made

### 1. Request Format Changes
**Before:**
- `text_file`: UploadFile (multipart form data)
- `images`: List[UploadFile] (multipart form data)
- `name`, `email`, `address`: Form fields

**After:**
- JSON request body with the following structure:
```json
{
    "text_data": "string",
    "image_urls": ["url1", "url2", ...],
    "name": "string",
    "email": "string", 
    "address": "string"
}
```

### 2. New Pydantic Model
Added `SelectTemplateRequest` model to validate the new request format:
```python
class SelectTemplateRequest(BaseModel):
    text_data: str
    image_urls: List[str]
    name: str
    email: str
    address: str
```

### 3. Image Processing Changes
- **Before**: Processed uploaded image files directly
- **After**: Downloads images from provided URLs using the `requests` library
- Added `download_image_from_url()` function to handle URL downloads
- Added error handling for failed image downloads

### 4. Response Changes
- **Before**: Returned filenames for assigned images
- **After**: Returns the original image URLs for assigned images

### 5. Dependencies
Added `requests==2.32.3` to `requirements.txt` for URL image downloading.

## Usage Example

### Python Client
```python
import requests

request_data = {
    "text_data": "Beautiful 3-bedroom villa with ocean views...",
    "image_urls": [
        "https://example.com/house1.jpg",
        "https://example.com/kitchen.jpg",
        "https://example.com/logo.png"
    ],
    "name": "John Doe",
    "email": "john@example.com",
    "address": "123 Main St"
}

response = requests.post(
    "http://localhost:2500/select-template/",
    json=request_data
)

result = response.json()
```

### cURL Example
```bash
curl -X POST "http://localhost:2500/select-template/" \
  -H "Content-Type: application/json" \
  -d '{
    "text_data": "Beautiful 3-bedroom villa...",
    "image_urls": ["https://example.com/image1.jpg"],
    "name": "John Doe",
    "email": "john@example.com",
    "address": "123 Main St"
  }'
```

## Testing
Use the provided `test_select_template.py` script to test the updated endpoint:

```bash
python test_select_template.py
```

## Benefits
1. **Simplified Integration**: No need to handle file uploads on the client side
2. **URL-based Images**: Can use images from any public URL (CDN, cloud storage, etc.)
3. **Better Error Handling**: Graceful handling of failed image downloads
4. **Cleaner API**: JSON-based requests are easier to work with than multipart form data

## Error Handling
- Invalid image URLs will be logged but won't stop processing of other images
- Failed image downloads return an "error" category in the results
- The endpoint continues processing even if some images fail to download 
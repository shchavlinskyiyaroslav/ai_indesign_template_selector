#!/usr/bin/env python3
"""
Test script for the updated select-template endpoint
Demonstrates how to send text data and image URLs instead of file uploads
"""

import requests
import json

# API endpoint
BASE_URL = "http://localhost:2500"
SELECT_TEMPLATE_URL = f"{BASE_URL}/select-template/"

def test_select_template():
    """Test the select-template endpoint with text data and image URLs"""
    
    # Sample request data
    request_data = {
        "text_data": """
        Beautiful 3-bedroom villa with stunning ocean views
        Located in the prestigious Sunset Hills neighborhood
        Features include:
        - Modern kitchen with granite countertops
        - Spacious master bedroom with ensuite
        - Large backyard perfect for entertaining
        - 2-car garage
        - Recently renovated bathrooms
        
        Price: $850,000
        Contact us today for a private viewing!
        """,
        "image_urls": [
            "https://images.unsplash.com/photo-1564013799919-ab600027ffc6?w=800",  # House exterior
            "https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=800",  # Kitchen
            "https://images.unsplash.com/photo-1586023492125-27b2c045efd7?w=800",  # Living room
            "https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?w=800",  # Bedroom
            "https://images.unsplash.com/photo-1560472354-b33ff0c44a43?w=800",  # Logo/company
        ],
        "name": "Sarah Johnson",
        "email": "sarah.johnson@realestate.com",
        "address": "123 Real Estate Ave, City, State 12345"
    }
    
    try:
        # Send POST request
        response = requests.post(
            SELECT_TEMPLATE_URL,
            json=request_data,
            headers={"Content-Type": "application/json"}
        )
        
        # Check if request was successful
        response.raise_for_status()
        
        # Parse and display results
        result = response.json()
        print("✅ Template selection successful!")
        print(f"Selected template: {result.get('template_name', 'Unknown')}")
        print("\n📋 Extracted and assigned fields:")
        
        for field, value in result.items():
            if field != "template_name":
                print(f"  {field}: {value}")
                
    except requests.exceptions.RequestException as e:
        print(f"❌ Request failed: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"Response status: {e.response.status_code}")
            print(f"Response body: {e.response.text}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    print("🚀 Testing updated select-template endpoint...")
    print("This test uses public image URLs from Unsplash")
    print("=" * 50)
    test_select_template() 
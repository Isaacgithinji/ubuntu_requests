#!/usr/bin/env python3
"""
Ubuntu Image Fetcher - Example Usage
Demonstrating various ways to use the image fetcher programmatically
"""

from ubuntu_image_fetcher import UbuntuImageFetcher

def example_single_download():
    """Example: Download a single image"""
    print("=== Single Image Download Example ===")
    
    fetcher = UbuntuImageFetcher()
    
    # Example image URLs (replace with actual URLs)
    test_url = "https://httpbin.org/image/jpeg"  # Test image
    
    success = fetcher.fetch_single_image(test_url)
    if success:
        print("✓ Single download completed successfully!")
    else:
        print("✗ Single download failed")

def example_multiple_downloads():
    """Example: Download multiple images"""
    print("\n=== Multiple Images Download Example ===")
    
    fetcher = UbuntuImageFetcher()
    
    # List of example URLs
    urls = [
        "https://httpbin.org/image/png",
        "https://httpbin.org/image/jpeg", 
        "https://httpbin.org/image/webp"
    ]
    
    fetcher.fetch_multiple_images(urls)
    print("✓ Multiple downloads completed!")

def example_with_statistics():
    """Example: Show download statistics"""
    print("\n=== Statistics Example ===")
    
    fetcher = UbuntuImageFetcher()
    fetcher.show_statistics()

def example_custom_directory():
    """Example: Use custom directory"""
    print("\n=== Custom Directory Example ===")
    
    # Create fetcher with custom directory
    fetcher = UbuntuImageFetcher("My_Custom_Images")
    
    test_url = "https://httpbin.org/image/svg"
    success = fetcher.fetch_single_image(test_url)
    
    if success:
        print("✓ Downloaded to custom directory!")

if __name__ == "__main__":
    print("🌍 Ubuntu Image Fetcher - Example Usage")
    print("🤝 Demonstrating Ubuntu principles in action\n")
    
    # Run examples
    example_single_download()
    example_multiple_downloads() 
    example_with_statistics()
    example_custom_directory()
    
    print("\n🌟 All examples completed!")
    print("🤲 Ubuntu wisdom: Learning together strengthens the community")
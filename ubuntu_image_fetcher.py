#!/usr/bin/env python3
"""
Ubuntu Image Fetcher
A tool for mindfully collecting images from the web

Embodying Ubuntu philosophy: "I am because we are"
- Community: Connecting to the global web community
- Respect: Graceful error handling and responsible downloading
- Sharing: Organizing resources for community benefit
- Practicality: Serving real needs while being mindful of others

Author: Ubuntu Community
License: MIT
"""

import requests
import os
import hashlib
import mimetypes
from urllib.parse import urlparse, unquote
from pathlib import Path
import json
from datetime import datetime
import time
import sys

class UbuntuImageFetcher:
    """
    A respectful image fetching tool that embodies Ubuntu principles
    """
    
    def __init__(self, base_dir="Fetched_Images"):
        self.base_dir = Path(base_dir)
        self.metadata_file = self.base_dir / "metadata.json"
        self.session = requests.Session()
        
        # Set respectful headers following Ubuntu principle of respect
        self.session.headers.update({
            'User-Agent': 'Ubuntu-Image-Fetcher/1.0 (Educational Purpose; Respectful Bot)',
            'Accept': 'image/*,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'DNT': '1',  # Do Not Track - respecting privacy
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        })
        
        # Load existing metadata for duplicate prevention
        self.metadata = self._load_metadata()
        
        # Supported image formats
        self.supported_formats = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp', '.svg', '.tiff', '.ico'}
        
        # Safety checks - Ubuntu principle of respect and community safety
        self.max_file_size = 50 * 1024 * 1024  # 50MB limit
        self.trusted_domains = set()  # Can be populated with known safe domains
        
    def _load_metadata(self):
        """Load metadata from JSON file to track downloaded images"""
        try:
            if self.metadata_file.exists():
                with open(self.metadata_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"⚠ Could not load metadata: {e}")
        return {}
    
    def _save_metadata(self):
        """Save metadata to JSON file"""
        try:
            self.base_dir.mkdir(parents=True, exist_ok=True)
            with open(self.metadata_file, 'w', encoding='utf-8') as f:
                json.dump(self.metadata, f, indent=2, default=str)
        except Exception as e:
            print(f"⚠ Could not save metadata: {e}")
    
    def _calculate_hash(self, content):
        """Calculate SHA-256 hash of content for duplicate detection"""
        return hashlib.sha256(content).hexdigest()
    
    def _extract_filename(self, url, content_type=None):
        """
        Extract appropriate filename from URL or generate one
        Respects original naming while ensuring safety
        """
        parsed_url = urlparse(url)
        filename = os.path.basename(unquote(parsed_url.path))
        
        # Clean filename of potentially unsafe characters
        unsafe_chars = '<>:"/\\|?*'
        for char in unsafe_chars:
            filename = filename.replace(char, '_')
        
        # If no filename or extension, generate one
        if not filename or '.' not in filename:
            # Try to determine extension from content type
            extension = '.jpg'  # Default
            if content_type:
                guessed_ext = mimetypes.guess_extension(content_type.split(';')[0])
                if guessed_ext and guessed_ext.lower() in self.supported_formats:
                    extension = guessed_ext
            
            # Generate filename with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"image_{timestamp}{extension}"
        
        # Ensure filename has supported extension
        file_ext = Path(filename).suffix.lower()
        if not file_ext or file_ext not in self.supported_formats:
            filename += '.jpg'
        
        return filename
    
    def _is_safe_to_download(self, url, response):
        """
        Implement safety checks before downloading
        Ubuntu principle: Respect for community safety
        """
        # Check content type
        content_type = response.headers.get('content-type', '').lower()
        if not content_type.startswith('image/'):
            return False, f"Content type '{content_type}' is not an image"
        
        # Check file size
        content_length = response.headers.get('content-length')
        if content_length and int(content_length) > self.max_file_size:
            size_mb = int(content_length) / (1024 * 1024)
            return False, f"File size ({size_mb:.1f}MB) exceeds limit ({self.max_file_size // (1024 * 1024)}MB)"
        
        # Check for potentially malicious URLs (basic check)
        parsed_url = urlparse(url)
        if parsed_url.hostname and any(suspicious in parsed_url.hostname.lower() 
                                     for suspicious in ['malware', 'phishing', 'spam']):
            return False, "URL appears suspicious"
        
        return True, "Safe to download"
    
    def _check_for_duplicate(self, content):
        """
        Check if image already exists using hash comparison
        Ubuntu principle: Avoid unnecessary duplication
        """
        content_hash = self._calculate_hash(content)
        
        for existing_hash, metadata in self.metadata.items():
            if existing_hash == content_hash:
                return True, metadata['filename']
        
        return False, None
    
    def fetch_single_image(self, url):
        """
        Fetch a single image with all safety and respect measures
        """
        print(f"🌐 Connecting to: {url}")
        
        try:
            # Make initial HEAD request to check headers (respectful approach)
            try:
                head_response = self.session.head(url, timeout=10, allow_redirects=True)
                if head_response.status_code == 200:
                    # Check important headers before full download
                    content_type = head_response.headers.get('content-type', '')
                    content_length = head_response.headers.get('content-length', '0')
                    
                    print(f"📋 Content-Type: {content_type}")
                    print(f"📏 Content-Length: {content_length} bytes")
                    
                    # Preliminary safety check
                    is_safe, safety_msg = self._is_safe_to_download(url, head_response)
                    if not is_safe:
                        print(f"🛑 Safety check failed: {safety_msg}")
                        return False
            except:
                print("ℹ HEAD request failed, proceeding with GET request")
            
            # Fetch the image with streaming to handle large files responsibly
            response = self.session.get(url, timeout=30, stream=True, allow_redirects=True)
            response.raise_for_status()  # Raise exception for bad status codes
            
            # Final safety check
            is_safe, safety_msg = self._is_safe_to_download(url, response)
            if not is_safe:
                print(f"🛑 Safety check failed: {safety_msg}")
                return False
            
            # Download content in chunks (respectful of memory)
            content = b''
            downloaded_size = 0
            
            print("⬇ Downloading...", end="", flush=True)
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    content += chunk
                    downloaded_size += len(chunk)
                    
                    # Safety check for size during download
                    if downloaded_size > self.max_file_size:
                        print(f"\n🛑 File too large (>{self.max_file_size // (1024 * 1024)}MB)")
                        return False
                    
                    # Show progress
                    if downloaded_size % (100 * 1024) == 0:  # Every 100KB
                        print(".", end="", flush=True)
            
            print(" ✓")
            
            # Check for duplicates
            is_duplicate, existing_filename = self._check_for_duplicate(content)
            if is_duplicate:
                print(f"🔄 Image already exists as: {existing_filename}")
                print("🤝 Ubuntu wisdom: Sharing without duplication strengthens community")
                return True
            
            # Create directory if it doesn't exist
            self.base_dir.mkdir(parents=True, exist_ok=True)
            
            # Extract filename
            content_type = response.headers.get('content-type')
            filename = self._extract_filename(url, content_type)
            
            # Ensure unique filename to avoid conflicts
            filepath = self.base_dir / filename
            counter = 1
            original_stem = filepath.stem
            original_suffix = filepath.suffix
            
            while filepath.exists():
                new_filename = f"{original_stem}_{counter}{original_suffix}"
                filepath = self.base_dir / new_filename
                counter += 1
            
            filename = filepath.name
            
            # Save the image
            with open(filepath, 'wb') as f:
                f.write(content)
            
            # Update metadata
            content_hash = self._calculate_hash(content)
            self.metadata[content_hash] = {
                'filename': filename,
                'url': url,
                'download_date': datetime.now().isoformat(),
                'file_size': len(content),
                'content_type': content_type
            }
            self._save_metadata()
            
            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")
            print(f"📊 File size: {len(content) / 1024:.1f} KB")
            
            return True
            
        except requests.exceptions.Timeout:
            print("⏰ Connection timeout - the server may be busy")
            print("🤝 Ubuntu wisdom: Patience strengthens community bonds")
            return False
        except requests.exceptions.ConnectionError:
            print("🌐 Connection error - unable to reach the server")
            print("🤝 Ubuntu wisdom: Not all connections succeed, but we keep trying")
            return False
        except requests.exceptions.HTTPError as e:
            print(f"🚫 HTTP error {e.response.status_code}: {e}")
            print("🤝 Ubuntu wisdom: Respectful requests honor the community")
            return False
        except requests.exceptions.RequestException as e:
            print(f"❌ Request error: {e}")
            return False
        except Exception as e:
            print(f"❌ An unexpected error occurred: {e}")
            return False
    
    def fetch_multiple_images(self, urls):
        """
        Fetch multiple images with respectful delays
        Challenge 1: Handle multiple URLs
        """
        successful_downloads = 0
        total_urls = len(urls)
        
        print(f"🚀 Preparing to fetch {total_urls} images")
        print("🤝 Ubuntu wisdom: Collective effort strengthens community\n")
        
        for i, url in enumerate(urls, 1):
            print(f"[{i}/{total_urls}] Processing URL:")
            if self.fetch_single_image(url.strip()):
                successful_downloads += 1
            
            # Respectful delay between downloads (Ubuntu principle of respect)
            if i < total_urls:
                print("⏸ Respectful pause...\n")
                time.sleep(2)
        
        print(f"\n🎉 Download complete!")
        print(f"✓ Successfully downloaded: {successful_downloads}/{total_urls} images")
        print("🌍 Community enriched through mindful sharing!")
    
    def show_statistics(self):
        """Display statistics about downloaded images"""
        if not self.metadata:
            print("📊 No images downloaded yet")
            return
        
        total_images = len(self.metadata)
        total_size = sum(meta['file_size'] for meta in self.metadata.values())
        
        print(f"\n📊 Ubuntu Image Fetcher Statistics")
        print(f"═══════════════════════════════════")
        print(f"Total images: {total_images}")
        print(f"Total size: {total_size / (1024 * 1024):.2f} MB")
        print(f"Average size: {(total_size / total_images) / 1024:.1f} KB per image")
        
        # Show recent downloads
        if total_images > 0:
            print(f"\n📋 Recent downloads:")
            sorted_meta = sorted(self.metadata.items(), 
                               key=lambda x: x[1]['download_date'], reverse=True)
            
            for i, (hash_val, meta) in enumerate(sorted_meta[:5]):
                print(f"  • {meta['filename']} ({meta['file_size'] / 1024:.1f} KB)")
        
        print("\n🤝 Ubuntu wisdom: Knowledge shared multiplies wisdom")

def main():
    """Main function implementing the Ubuntu philosophy"""
    print("🌍 Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web")
    print("═════════════════════════════════════════════════")
    print("🤝 Ubuntu Philosophy: 'I am because we are'")
    print("   • Community: Connecting respectfully")
    print("   • Respect: Handling errors gracefully") 
    print("   • Sharing: Organizing for community benefit")
    print("   • Practicality: Serving real needs\n")
    
    fetcher = UbuntuImageFetcher()
    
    while True:
        print("Choose an option:")
        print("1. Download single image")
        print("2. Download multiple images")
        print("3. View statistics")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '1':
            print("\n--- Single Image Download ---")
            url = input("Please enter the image URL: ").strip()
            
            if not url:
                print("⚠ URL cannot be empty")
                continue
                
            if not url.startswith(('http://', 'https://')):
                print("⚠ Please enter a valid URL starting with http:// or https://")
                continue
            
            success = fetcher.fetch_single_image(url)
            if success:
                print("\n🌟 Connection strengthened. Community enriched.")
            else:
                print("\n🤲 Though this attempt didn't succeed, we grow through trying.")
        
        elif choice == '2':
            print("\n--- Multiple Images Download ---")
            print("Enter image URLs (one per line, empty line to finish):")
            
            urls = []
            while True:
                url = input().strip()
                if not url:
                    break
                if url.startswith(('http://', 'https://')):
                    urls.append(url)
                else:
                    print("⚠ Skipping invalid URL:", url)
            
            if urls:
                fetcher.fetch_multiple_images(urls)
            else:
                print("⚠ No valid URLs provided")
        
        elif choice == '3':
            fetcher.show_statistics()
        
        elif choice == '4':
            print("\n🙏 Thank you for using Ubuntu Image Fetcher")
            print("🌍 May your digital journey strengthen community bonds")
            print("🤝 Ubuntu wisdom: 'A person is a person through other persons'")
            break
        
        else:
            print("⚠ Invalid choice. Please select 1-4.")
        
        print("\n" + "─" * 50 + "\n")

if __name__ == "__main__":
    main()
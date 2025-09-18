# Ubuntu Image Fetcher 🌍

> *"I am because we are"* - Ubuntu Philosophy

A respectful and community-minded image fetching tool that embodies the Ubuntu philosophy of connection, respect, sharing, and practicality.

## 🤝 Ubuntu Principles Implemented

- **Community**: Connects respectfully to the global web community
- **Respect**: Graceful error handling and responsible downloading practices
- **Sharing**: Organizes images for community benefit with metadata tracking  
- **Practicality**: Serves real needs while being mindful of others

## ✨ Features

### Core Features
- ✅ Single image downloading with URL validation
- ✅ Multiple image batch downloading
- ✅ Automatic directory creation (`Fetched_Images/`)
- ✅ Intelligent filename extraction and generation
- ✅ Comprehensive error handling
- ✅ Progress tracking and user feedback

### Advanced Features (Challenges Completed)
- 🔄 **Duplicate Prevention**: SHA-256 hash comparison prevents duplicate downloads
- 🛡️ **Safety Checks**: File size limits, content type validation, and basic security checks
- 📊 **Metadata Tracking**: JSON-based metadata storage with download history
- 🌐 **HTTP Header Validation**: Checks Content-Type, Content-Length before downloading
- ⏸️ **Respectful Delays**: Implements delays between batch downloads
- 📈 **Statistics**: View download statistics and history

## 🚀 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/Ubuntu_Requests.git
   cd Ubuntu_Requests
   ```

2. **Install required dependencies**:
   ```bash
   pip install requests
   ```

3. **Run the application**:
   ```bash
   python ubuntu_image_fetcher.py
   ```

## 📖 Usage

### Single Image Download
```bash
python ubuntu_image_fetcher.py
# Choose option 1
# Enter image URL when prompted
```

### Multiple Images Download
```bash
python ubuntu_image_fetcher.py  
# Choose option 2
# Enter URLs one per line, empty line to finish
```

### View Statistics
```bash
python ubuntu_image_fetcher.py
# Choose option 3 to see download history and statistics
```

## 🛡️ Safety Features

The application implements several safety measures following Ubuntu principles:

- **File Size Limits**: 50MB maximum per image
- **Content Type Validation**: Only downloads actual image files
- **Duplicate Prevention**: Hash-based duplicate detection
- **Respectful Headers**: Identifies as educational tool
- **Safe Filename Generation**: Removes unsafe characters
- **Memory Efficient**: Streams large files instead of loading entirely into memory

## 📁 File Structure

```
Ubuntu_Requests/
├── ubuntu_image_fetcher.py    # Main application
├── README.md                  # This file
├── requirements.txt           # Python dependencies  
├── examples/                  # Example usage
└── Fetched_Images/           # Created automatically
    ├── metadata.json         # Download metadata
    └── [downloaded images]   # Your fetched images
```

## 🌟 Example Output

```
🌍 Welcome to the Ubuntu Image Fetcher
A tool for mindfully collecting images from the web
═════════════════════════════════════════════════
🤝 Ubuntu Philosophy: 'I am because we are'
   • Community: Connecting respectfully
   • Respect: Handling errors gracefully
   • Sharing: Organizing for community benefit
   • Practicality: Serving real needs

Please enter the image URL: https://example.com/ubuntu-wallpaper.jpg
🌐 Connecting to: https://example.com/ubuntu-wallpaper.jpg
📋 Content-Type: image/jpeg
📏 Content-Length: 245760 bytes
⬇ Downloading... ✓
✓ Successfully fetched: ubuntu-wallpaper.jpg
✓ Image saved to Fetched_Images/ubuntu-wallpaper.jpg
📊 File size: 240.0 KB

🌟 Connection strengthened. Community enriched.
```

## 🧪 Technical Implementation

### Libraries Used
- **`requests`**: HTTP library for fetching images
- **`os` & `pathlib`**: File system operations
- **`hashlib`**: SHA-256 hashing for duplicate detection
- **`json`**: Metadata storage
- **`urllib.parse`**: URL parsing and validation
- **`mimetypes`**: Content type detection

### Key Methods
- `fetch_single_image()`: Downloads single image with all safety checks
- `fetch_multiple_images()`: Batch download with respectful delays
- `_is_safe_to_download()`: Comprehensive safety validation
- `_check_for_duplicate()`: Hash-based duplicate detection
- `_extract_filename()`: Intelligent filename extraction

## 🎯 Assignment Requirements Met

✅ **Basic Requirements**:
- Prompts user for image URL
- Creates "Fetched_Images" directory  
- Downloads image using `requests` library
- Saves with appropriate filename
- Graceful error handling
- Uses `os.makedirs()` with `exist_ok=True`

✅ **Challenge Questions**:
1. **Multiple URLs**: Implemented batch downloading
2. **Safety Precautions**: File size limits, content validation, safe domains
3. **Duplicate Prevention**: SHA-256 hash comparison system
4. **HTTP Headers**: Content-Type and Content-Length validation

## 🤲 Ubuntu Wisdom

*"A person is a person through other persons."*

This tool embodies the Ubuntu philosophy by:
- Connecting respectfully to the web community
- Sharing resources mindfully 
- Handling failures with grace
- Building something practical for community benefit

## 🙏 Contributing

In the spirit of Ubuntu, contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes with respect for the Ubuntu principles
4. Submit a pull request

## 📄 License

MIT License - Feel free to use, modify, and share in the spirit of Ubuntu.

---

*"The wisdom of Ubuntu teaches us that our humanity is affirmed through recognizing the humanity of others."*

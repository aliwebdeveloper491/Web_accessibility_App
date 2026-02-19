# config.py
import pytesseract
import os

def setup_tesseract():
    """Configure Tesseract OCR path for Windows"""
    # Try common installation paths
    possible_paths = [
        'C:\Program Files\Tesseract-OCR\tesseract.exe',
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            pytesseract.pytesseract.tesseract_cmd = path
            print(f"✓ Tesseract found at: {path}")
            return True
    
    print("✗ Tesseract not found. Please install it.")
    return False

# Auto-configure on import
setup_tesseract()
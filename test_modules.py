# test_modules.py
try:
    import nltk
    print("✅ NLTK installed successfully")
except ImportError:
    print("❌ NLTK not installed")

try:
    import pytesseract
    print("✅ Pytesseract installed successfully")
except ImportError:
    print("❌ Pytesseract not installed")

try:
    import speech_recognition
    print("✅ SpeechRecognition installed successfully")
except ImportError:
    print("❌ SpeechRecognition not installed")

# Test Tesseract path
try:
    import pytesseract
    pytesseract.get_tesseract_version()
    print("✅ Tesseract OCR found")
except:
    print("❌ Tesseract OCR not found or not in PATH")
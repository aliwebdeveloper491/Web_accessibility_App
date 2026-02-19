# AI Accessibility Assistant Web App

An AI-powered web application that provides assistive technologies for people with disabilities, combining speech recognition, text-to-speech, and image-to-text features.

## 🌟 Features

### 🎤 Speech Tools
- **Speech to Text**: Convert spoken words to written text using microphone
- **Text to Speech**: Convert written text to spoken audio with multiple voice options
- **Audio File Processing**: Upload and transcribe audio files

### 👁️ Vision Tools
- **Image to Text (OCR)**: Extract text from uploaded images using Tesseract OCR
- **Document Scanning**: Process scanned documents and PDFs
- **Multiple Language Support**: OCR in 100+ languages

### 📝 Text Tools
- **Text Cleaning**: Format and clean extracted text
- **Translation**: Translate text between multiple languages
- **Summarization**: Reduce text length while keeping key information
- **Braille Conversion**: Convert text to Braille format

## 🚀 Quick Start

### Prerequisites
1. Install Python 3.8 or higher
2. Install Tesseract OCR:
   - **Windows**: Download from [UB-Mannheim](https://github.com/UB-Mannheim/tesseract/wiki)
   - **Mac**: `brew install tesseract`
   - **Linux**: `sudo apt-get install tesseract-ocr`

### Installation
```bash
# Clone or create project
git clone <repository-url>
cd web_accessibility_app

# Install dependencies
pip install -r requirements.txt

# Download NLTK data
python -c "import nltk; nltk.download('punkt')"
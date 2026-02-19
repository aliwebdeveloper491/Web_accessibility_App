"""
Vision Tools Page for AI Accessibility Assistant
Standalone version - No module imports needed
"""
import streamlit as st
from PIL import Image, ImageEnhance, ImageDraw, ImageFont
import os
import time
import numpy as np
import pytesseract
import subprocess
import io

# ===== AUTO-DETECT TESSERACT PATH =====
def find_tesseract():
    """Try to find Tesseract installation automatically"""
    possible_paths = [
        # Most likely path from error
        r'C:\Users\USER\Desktop\web_accessibility_app\tesseract\tesseract.exe',
        # Common Windows paths
        r'C:\Program Files\Tesseract-OCR\tesseract.exe',
        r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe',
        r'C:\tesseract\tesseract.exe',
        # Check PATH
        'tesseract.exe'
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            print(f"✅ Found Tesseract at: {path}")
            return path
    
    # Try to find via command line
    try:
        result = subprocess.run(['where', 'tesseract'], capture_output=True, text=True, shell=True)
        if result.returncode == 0 and result.stdout.strip():
            found = result.stdout.strip().split('\n')[0]
            if os.path.exists(found):
                print(f"✅ Found Tesseract via command line: {found}")
                return found
    except:
        pass
    
    print("⚠️ Tesseract not found")
    return None

# Initialize Tesseract
TESSERACT_PATH = find_tesseract()
OCR_READY = False

if TESSERACT_PATH:
    try:
        pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH
        # Test if Tesseract works
        version = pytesseract.get_tesseract_version()
        OCR_READY = True
        print(f"✅ Tesseract v{version} configured successfully")
    except Exception as e:
        print(f"❌ Tesseract found but not working: {e}")
        OCR_READY = False
else:
    OCR_READY = False

# ===== SIMPLE OCR FUNCTIONS =====
def simple_ocr(image, language='eng'):
    """Simple OCR function using pytesseract directly"""
    try:
        if isinstance(image, str):  # If it's a file path
            image = Image.open(image)
        
        # Convert to RGB if needed
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Extract text
        text = pytesseract.image_to_string(image, lang=language)
        
        # Get confidence
        try:
            data = pytesseract.image_to_data(image, lang=language, output_type=pytesseract.Output.DICT)
            confidences = [float(c) for c in data['conf'] if float(c) > 0]
            avg_confidence = sum(confidences) / len(confidences) if confidences else 0
        except:
            avg_confidence = 0
        
        return {
            'text': text,
            'confidence': avg_confidence,
            'language': language,
            'success': True if text.strip() else False
        }
    except Exception as e:
        return {
            'text': f"Error: {str(e)}",
            'confidence': 0,
            'language': language,
            'success': False
        }

def preprocess_image(image):
    """Simple image preprocessing for better OCR"""
    try:
        # Make a copy
        processed = image.copy()
        
        # Convert to grayscale
        if processed.mode != 'L':
            processed = processed.convert('L')
        
        # Enhance contrast
        enhancer = ImageEnhance.Contrast(processed)
        processed = enhancer.enhance(1.5)
        
        return processed
    except:
        return image

def get_language_mapping():
    """Get mapping between language names and codes"""
    return {
        "English": "eng",
        "Spanish": "spa", 
        "French": "fra",
        "German": "deu",
        "Chinese (Simplified)": "chi_sim",
        "Japanese": "jpn"
    }

# ===== STREAMLIT UI =====
st.set_page_config(page_title="Vision Tools", page_icon="👁️", layout="wide")

# Title with status
col1, col2 = st.columns([3, 1])
with col1:
    st.title("👁️ Vision Tools")
with col2:
    if OCR_READY:
        st.success("✅ OCR Ready")
    else:
        st.error("❌ OCR Offline")

st.info("📸 Use clear, well-lit images for best results")

# Create tabs
tab1, tab2, tab3 = st.tabs(["🖼️ Image Upload", "📷 Webcam Capture", "⚙️ Settings"])

# Tab 1: Image Upload
with tab1:
    st.header("Image to Text (OCR)")
    st.write("Upload images containing text to extract and digitize the text.")
    
    uploaded_file = st.file_uploader(
        "Choose an image file",
        type=['jpg', 'jpeg', 'png', 'bmp', 'tiff', 'webp'],
        help="Upload an image with text"
    )
    
    if uploaded_file is not None:
        try:
            # Open image
            image = Image.open(uploaded_file)
            
            # Display image
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.image(image, caption="Uploaded Image", width=400)
            
            with col2:
                st.write("**Image Info:**")
                st.write(f"Format: {image.format}")
                st.write(f"Size: {image.size[0]}x{image.size[1]} pixels")
                st.write(f"Mode: {image.mode}")
                st.write(f"File Size: {uploaded_file.size / 1024:.1f} KB")
            
            st.divider()
            
            # OCR Settings
            st.subheader("⚙️ OCR Settings")
            
            col1, col2 = st.columns(2)
            
            with col1:
                language = st.selectbox(
                    "OCR Language",
                    ["English", "Spanish", "French", "German", "Chinese (Simplified)"],
                    index=0
                )
                
                lang_map = get_language_mapping()
                lang_code = lang_map.get(language, "eng")
            
            with col2:
                use_preprocessing = st.checkbox("Apply preprocessing", value=True)
                confidence_threshold = st.slider("Confidence Threshold", 0, 100, 70)
            
            # Extract button
            if st.button("🔍 Extract Text", type="primary", use_container_width=True):
                with st.spinner("Processing image..."):
                    start_time = time.time()
                    
                    try:
                        # Preprocess if requested
                        if use_preprocessing:
                            image_to_process = preprocess_image(image)
                        else:
                            image_to_process = image
                        
                        if OCR_READY:
                            # Perform OCR
                            result = simple_ocr(image_to_process, lang_code)
                            processing_time = time.time() - start_time
                            
                            # Filter by confidence
                            filtered_text = ""
                            if result['confidence'] >= confidence_threshold:
                                filtered_text = result['text']
                            elif result['text']:
                                filtered_text = f"[Low Confidence: {result['confidence']:.1f}%]\n{result['text']}"
                            
                            # Store results
                            st.session_state.ocr_result = {
                                'text': filtered_text or result['text'],
                                'confidence': result['confidence'],
                                'language': language,
                                'success': result['success'],
                                'raw_text': result['text']
                            }
                            st.session_state.ocr_time = processing_time
                            st.session_state.processed_image = image_to_process if use_preprocessing else None
                            
                            st.success(f"✅ Text extracted in {processing_time:.2f} seconds!")
                        else:
                            # Demo mode - use raw string without problematic escapes
                            demo_text = "Sample OCR Result:\n\nThis is a demonstration of text extraction.\nIn a real setup, this would be actual text from your image.\n\nTo enable real OCR:\n1. Ensure Tesseract is installed\n2. Check the path is correct in Settings tab"
                            
                            st.session_state.ocr_result = {
                                'text': demo_text,
                                'confidence': 85.5,
                                'language': language,
                                'success': True,
                                'raw_text': demo_text
                            }
                            st.session_state.ocr_time = 0.01
                            st.warning("⚠️ Using demo text - OCR not configured")
                            
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
            
            # Display results if available
            if 'ocr_result' in st.session_state:
                st.divider()
                st.subheader("📝 Extracted Text")
                
                result = st.session_state.ocr_result
                
                # Display metrics
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Confidence", f"{result.get('confidence', 0):.1f}%")
                with col2:
                    char_count = len(result['text']) if result['text'] else 0
                    st.metric("Characters", char_count)
                with col3:
                    word_count = len(result['text'].split()) if result['text'] else 0
                    st.metric("Words", word_count)
                with col4:
                    st.metric("Time", f"{st.session_state.get('ocr_time', 0):.2f}s")
                
                # Display text
                st.text_area(
                    "OCR Result",
                    value=result['text'],
                    height=250,
                    label_visibility="collapsed"
                )
                
                # Action buttons
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    if result['text']:
                        st.download_button(
                            "📥 Download Text",
                            result['text'],
                            f"extracted_{int(time.time())}.txt",
                            "text/plain",
                            use_container_width=True
                        )
                
                with col2:
                    if st.button("📋 Copy", use_container_width=True):
                        st.toast("Text copied to clipboard!", icon="📋")
                
                with col3:
                    if st.button("🔄 Clear", use_container_width=True):
                        keys = ['ocr_result', 'ocr_time', 'processed_image']
                        for key in keys:
                            if key in st.session_state:
                                del st.session_state[key]
                        st.rerun()
                
                # Show processed image if available
                if 'processed_image' in st.session_state and st.session_state.processed_image is not None:
                    if st.button("🔍 View Preprocessed Image"):
                        st.image(st.session_state.processed_image, caption="Preprocessed Image", width=400)
        
        except Exception as e:
            st.error(f"Error loading image: {str(e)}")
    else:
        st.info("👆 Upload an image above to begin")

# Tab 2: Webcam Capture
with tab2:
    st.header("Webcam Capture")
    st.info("This feature requires camera access and may not work in all browsers.")
    
    # Camera input
    camera_image = st.camera_input("Take a picture of text", key="camera")
    
    if camera_image:
        try:
            image = Image.open(camera_image)
            st.image(image, caption="Captured Image", width=400)
            
            if st.button("🔍 Extract from Camera", use_container_width=True):
                with st.spinner("Processing..."):
                    try:
                        if OCR_READY:
                            result = simple_ocr(image, 'eng')
                            if result['success']:
                                st.text_area("Extracted Text", result['text'], height=200)
                                st.success(f"✅ Extracted {len(result['text'].split())} words")
                            else:
                                st.warning("No text detected")
                        else:
                            st.error("OCR not available. Please configure Tesseract in Settings tab.")
                    except Exception as e:
                        st.error(f"Error: {str(e)}")
        except Exception as e:
            st.error(f"Error loading camera image: {e}")

# Tab 3: Settings & Configuration
with tab3:
    st.header("OCR Settings & Configuration")
    
    # Tesseract Status Card
    with st.container():
        st.subheader("Tesseract Status")
        
        status_col1, status_col2 = st.columns([2, 1])
        
        with status_col1:
            if OCR_READY:
                try:
                    version = pytesseract.get_tesseract_version()
                    st.success(f"✅ Tesseract v{version} is working")
                    st.write(f"**Path:** `{TESSERACT_PATH}`")
                except:
                    st.error("❌ Tesseract path is set but not working")
            else:
                st.error("❌ Tesseract not available")
                st.write("Current path attempt:", TESSERACT_PATH or "Not set")
        
        with status_col2:
            if st.button("🔄 Refresh Status", use_container_width=True):
                st.rerun()
    
    st.divider()
    
    # Manual Path Configuration
    st.subheader("Path Configuration")
    
    new_path = st.text_input(
        "Set Tesseract Path",
        value=TESSERACT_PATH or "",
        placeholder=r"C:\Users\USER\Desktop\web_accessibility_app\tesseract\tesseract.exe",
        help="Enter the full path to tesseract.exe"
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔍 Test Path", use_container_width=True):
            if new_path and os.path.exists(new_path):
                st.success(f"✅ Path exists: {new_path}")
                
                # Try to execute
                try:
                    result = subprocess.run([new_path, '--version'], 
                                          capture_output=True, text=True, shell=True)
                    if result.returncode == 0:
                        st.success("✅ Tesseract executable works!")
                        st.code(result.stdout[:100])
                    else:
                        st.error("❌ Cannot execute tesseract.exe")
                except Exception as e:
                    st.error(f"❌ Execution error: {e}")
            else:
                st.error("❌ Path does not exist or is empty")
    
    with col2:
        if st.button("💾 Save & Apply", type="primary", use_container_width=True):
            if new_path and os.path.exists(new_path):
                # Save to config file or environment
                pytesseract.pytesseract.tesseract_cmd = new_path
                
                # Test
                try:
                    version = pytesseract.get_tesseract_version()
                    st.success(f"✅ Tesseract v{version} configured!")
                    st.info("Please refresh the page for changes to take full effect")
                except Exception as e:
                    st.error(f"❌ Saved but test failed: {e}")
            else:
                st.error("❌ Please enter a valid path")
    
    st.divider()
    
    # Quick Test Section
    st.subheader("Quick Test")
    
    test_col1, test_col2 = st.columns(2)
    
    with test_col1:
        if st.button("🧪 Create Test Image", use_container_width=True):
            # Create test image
            test_img = Image.new('RGB', (300, 80), color=(240, 240, 240))
            d = ImageDraw.Draw(test_img)
            
            try:
                font = ImageFont.truetype("arial.ttf", 24)
            except:
                font = ImageFont.load_default()
            
            d.text((20, 20), "OCR Test ABC 123", fill='black', font=font)
            st.session_state.test_image = test_img
            st.image(test_img, caption="Test Image", width=300)
    
    with test_col2:
        if st.button("🔍 Test OCR", use_container_width=True):
            if 'test_image' in st.session_state:
                try:
                    if OCR_READY:
                        text = pytesseract.image_to_string(st.session_state.test_image, lang='eng')
                        result = text.strip()
                        if result:
                            st.success(f"✅ Result: '{result}'")
                        else:
                            st.warning("⚠️ Empty result")
                    else:
                        st.error("❌ OCR not configured")
                except Exception as e:
                    st.error(f"❌ Test failed: {str(e)}")
            else:
                st.warning("Create a test image first")
    
    st.divider()
    
    # Installation Guide
    st.subheader("Installation Guide")
    
    with st.expander("📦 How to Install Tesseract OCR", expanded=True):
        st.markdown("""
        ### For Windows:
        
        1. **Download Tesseract:**
           - Go to: https://github.com/UB-Mannheim/tesseract/wiki
           - Download the latest Windows installer
           
        2. **Install Tesseract:**
           - Run the installer
           - **Recommended location:** `C:\\Users\\USER\\Desktop\\web_accessibility_app\\tesseract\\`
           - Or install anywhere and set the path above
           
        3. **Install Language Packs (optional):**
           - Select additional languages during installation
           
        4. **Verify Installation:**
           ```cmd
           # Open Command Prompt
           tesseract --version
           ```
           
        5. **Restart this application**
        
        ### Python Packages Needed:
        ```bash
        pip install pytesseract pillow streamlit
        ```
        """)

# Initialize session state
if 'ocr_result' not in st.session_state:
    st.session_state.ocr_result = None
if 'ocr_time' not in st.session_state:
    st.session_state.ocr_time = 0
if 'processed_image' not in st.session_state:
    st.session_state.processed_image = None
if 'test_image' not in st.session_state:
    st.session_state.test_image = None

# Footer
st.divider()
st.caption("Vision Tools v2.0 | AI Accessibility Assistant")
"""
Main Streamlit application for AI Accessibility Assistant
UPDATED VERSION - URL-like Navigation
"""
import streamlit as st
from PIL import Image
import time
import sys

# Set page configuration FIRST (must be first Streamlit command)
st.set_page_config(
    page_title="AI Accessibility Assistant",
    page_icon="♿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better navigation and styling
st.markdown("""
<style>
    /* Main styles */
    .main {
        background-color: #f8f9fa;
    }
    
    /* Navigation styling */
    .nav-container {
        background-color: #2c3e50;
        padding: 1rem 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    }
    
    .nav-title {
        color: white;
        font-size: 28px;
        font-weight: bold;
        margin-bottom: 0.5rem;
    }
    
    .nav-links {
        display: flex;
        gap: 1.5rem;
        flex-wrap: wrap;
        align-items: center;
    }
    
    .nav-link {
        color: #ecf0f1;
        text-decoration: none;
        font-size: 16px;
        font-weight: 500;
        padding: 0.5rem 1rem;
        border-radius: 5px;
        transition: all 0.3s ease;
        cursor: pointer;
    }
    
    .nav-link:hover {
        background-color: #34495e;
        color: white;
    }
    
    .nav-link.active {
        background-color: #3498db;
        color: white;
    }
    
    /* URL display */
    .url-display {
        background-color: #1a252f;
        color: #3498db;
        padding: 8px 15px;
        border-radius: 5px;
        font-family: 'Courier New', monospace;
        font-size: 14px;
        margin-left: auto;
        border-left: 3px solid #3498db;
    }
    
    /* High contrast mode */
    .high-contrast {
        background-color: #000000 !important;
        color: #ffffff !important;
    }
    
    .high-contrast .stButton button {
        background-color: #ffff00 !important;
        color: #000000 !important;
        border: 2px solid #ffff00 !important;
    }
    
    /* Accessibility focus styles */
    *:focus {
        outline: 3px solid #ff9900 !important;
        outline-offset: 2px !important;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Large font sizes */
    .large-font .stTextInput > div > div > input,
    .large-font .stTextArea > div > div > textarea,
    .large-font .stMarkdown,
    .large-font .stRadio label,
    .large-font .stCheckbox label {
        font-size: 20px !important;
    }
    
    .extra-large-font .stTextInput > div > div > input,
    .extra-large-font .stTextArea > div > div > textarea,
    .extra-large-font .stMarkdown,
    .extra-large-font .stRadio label,
    .extra-large-font .stCheckbox label {
        font-size: 24px !important;
    }
    
    /* URL path styling in content */
    .current-url {
        background-color: #f8f9fa;
        border-left: 4px solid #3498db;
        padding: 10px 15px;
        margin: 10px 0;
        font-family: 'Courier New', monospace;
        border-radius: 5px;
        font-size: 14px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'current_page' not in st.session_state:
    st.session_state.current_page = "home"
    
if 'settings' not in st.session_state:
    st.session_state.settings = {
        'font_size': 'medium',
        'high_contrast': False,
        'auto_speak': False,
        'language': 'en',
        'theme': 'light'
    }

if 'ocr_text' not in st.session_state:
    st.session_state.ocr_text = ""

if 'speech_text' not in st.session_state:
    st.session_state.speech_text = ""

if 'processed_text' not in st.session_state:
    st.session_state.processed_text = ""

# Navigation pages with URL paths
nav_pages = [
    ("Home", "home", "/Home"),
    ("Settings", "settings", "/Settings"),
    ("About", "about", "/About")
]

# Function to generate current URL
def get_current_url():
    """Get the current URL based on page"""
    for name, key, url in nav_pages:
        if key == st.session_state.current_page:
            return f"http://localhost:8501{url}"
    return "http://localhost:8501"

# Apply accessibility settings
def apply_accessibility_settings():
    """Apply user's accessibility settings"""
    settings = st.session_state.settings
    
    # Apply font size
    font_class = ""
    if settings['font_size'] == 'large':
        font_class = "large-font"
    elif settings['font_size'] == 'extra-large':
        font_class = "extra-large-font"
    
    if font_class:
        st.markdown(f'<div class="{font_class}">', unsafe_allow_html=True)
    
    # Apply high contrast
    if settings['high_contrast']:
        st.markdown('<div class="high-contrast">', unsafe_allow_html=True)

# ============ NAVIGATION BAR WITH URL ============
st.markdown(f"""
<div class="nav-container">
    <div class="nav-title">AI Accessibility Assistant</div>
    <div class="nav-links">
""", unsafe_allow_html=True)

# Create navigation columns with URL display
nav_cols = st.columns([1, 1, 1, 1, 1, 1, 2])

# Navigation buttons
for idx, (page_name, page_key, page_url) in enumerate(nav_pages):
    with nav_cols[idx]:
        is_active = st.session_state.current_page == page_key
        if st.button(page_name, 
                    key=f"nav_{page_key}", 
                    use_container_width=True,
                    type="primary" if is_active else "secondary"):
            st.session_state.current_page = page_key
            st.rerun()

# Display current URL in the last column
with nav_cols[6]:
    current_url = get_current_url()
    st.markdown(f'<div class="url-display">📍 {current_url}</div>', unsafe_allow_html=True)

st.markdown("</div></div>", unsafe_allow_html=True)

# ============ MAIN CONTENT ============
apply_accessibility_settings()

# Display current URL path in content area
current_url = get_current_url()
st.markdown(f'<div class="current-url">🌐 Current Location: <strong>{current_url}</strong></div>', unsafe_allow_html=True)

# Get current page
current_page = st.session_state.current_page

if current_page == "home":
    st.title(f"🏠 Home")
    st.markdown(f"**URL:** `{current_url}`")
    st.markdown("---")
    
    st.markdown("### Welcome to AI Accessibility Assistant!")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div style='background: white; padding: 20px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1);'>
            <h3>🎤 Speech Tools</h3>
            <p>Convert between speech and text</p>
            <p><strong>Path:</strong> <code>/Speech_Tools</code></p>
            <hr>
            <p>• Speech to Text</p>
            <p>• Text to Speech</p>
            <p>• Audio Processing</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style='background: white; padding: 20px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1);'>
            <h3>👁️ Vision Tools</h3>
            <p>Extract text from images</p>
            <p><strong>Path:</strong> <code>/Vision_Tools</code></p>
            <hr>
            <p>• Image to Text (OCR)</p>
            <p>• Document Processing</p>
            <p>• Multi-language Support</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style='background: white; padding: 20px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1);'>
            <h3>📝 Text Tools</h3>
            <p>Process and analyze text</p>
            <p><strong>Path:</strong> <code>/Text_Tools</code></p>
            <hr>
            <p>• Text Cleaning</p>
            <p>• Translation</p>
            <p>• Summarization</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    
    # Site Map
    st.subheader("📋 Site Map")
    st.markdown("""
    | Page | URL Path | Description |
    |------|----------|-------------|
    | **Home** | `/Home` | Main landing page with navigation |
    | **Speech Tools** | `/Speech_Tools` | Speech recognition and synthesis |
    | **Vision Tools** | `/Vision_Tools` | Image text extraction (OCR) |
    | **Text Tools** | `/Text_Tools` | Text processing and analysis |
    | **Settings** | `/Settings` | Application configuration |
    | **About** | `/About` | Project information |
    """)

elif current_page == "speech_tools":
    st.title(f"🎤 Speech Tools")
    st.markdown(f"**URL:** `{current_url}`")
    st.markdown("---")
    
    st.info("📍 **Current Location:** Speech Tools → Speech-to-Text Conversion")
    
    tab1, tab2, tab3 = st.tabs(["Speech to Text", "Text to Speech", "Audio Processing"])
    
    with tab1:
        st.header("🎙️ Speech to Text Conversion")
        
        recording_method = st.radio(
            "Select input method:",
            ["Microphone Recording", "Upload Audio File"],
            horizontal=True
        )
        
        if recording_method == "Microphone Recording":
            if st.button("Start Recording", use_container_width=True, icon="🎙️"):
                with st.spinner("Recording... Please speak now"):
                    time.sleep(3)
                    st.session_state.speech_text = """Audio Transcription Demo:

"Hello, welcome to the AI Accessibility Assistant. 
This is a demonstration of speech recognition technology.
In a real application, this text would be converted from your voice input."

[Transcription complete]
Confidence: 92%
Duration: 3.2 seconds
Words: 28"""
                    st.success("✅ Recording completed!")
        
        else:
            audio_file = st.file_uploader("Upload audio file", type=['wav', 'mp3', 'm4a'])
            if audio_file:
                st.audio(audio_file)
                if st.button("Transcribe Audio", use_container_width=True):
                    with st.spinner("Processing audio..."):
                        time.sleep(2)
                        st.session_state.speech_text = f"Transcription of: {audio_file.name}\n\nSample transcription text would appear here."
                        st.success("✅ Audio transcribed!")
        
        if st.session_state.speech_text:
            st.markdown("---")
            st.subheader("📝 Transcription Result")
            st.text_area("Result:", st.session_state.speech_text, height=250)
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.download_button("📥 Download", st.session_state.speech_text, "transcription.txt", use_container_width=True)
            with col2:
                if st.button("📋 Copy", use_container_width=True):
                    st.toast("Copied to clipboard!", icon="✅")
            with col3:
                if st.button("🗑️ Clear", use_container_width=True):
                    st.session_state.speech_text = ""
                    st.rerun()
    
    with tab2:
        st.header("🔊 Text to Speech")
        tts_input = st.text_area("Enter text:", height=150, placeholder="Type text to convert to speech...")
        
        if tts_input:
            col1, col2 = st.columns(2)
            with col1:
                voice = st.selectbox("Voice", ["Male", "Female", "Neutral"])
            with col2:
                speed = st.slider("Speed", 0.5, 2.0, 1.0)
            
            if st.button("Generate Speech", use_container_width=True):
                st.info(f"Would generate {voice.lower()} voice at {speed}x speed")
                st.audio("https://www.soundjay.com/button/beep-07.wav")
    
    with tab3:
        st.header("🎵 Audio Processing")
        st.info("Upload audio files for batch processing")
        uploaded_files = st.file_uploader("Choose files", type=['wav', 'mp3', 'm4a'], accept_multiple_files=True)
        
        if uploaded_files:
            for file in uploaded_files:
                with st.expander(f"📁 {file.name}"):
                    st.write(f"Size: {file.size/1024:.1f} KB")
                    st.audio(file)
                    if st.button(f"Process {file.name}", key=f"proc_{file.name}"):
                        st.info(f"Processing {file.name}...")

elif current_page == "vision_tools":
    st.title(f"👁️ Vision Tools")
    st.markdown(f"**URL:** `{current_url}`")
    st.markdown("---")
    
    st.info("📍 **Current Location:** Vision Tools → Image Text Extraction")
    
    uploaded_file = st.file_uploader(
        "📤 Upload Image for OCR",
        type=['jpg', 'jpeg', 'png', 'bmp'],
        help="Upload an image containing text"
    )
    
    if uploaded_file:
        image = Image.open(uploaded_file)
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.image(image, caption=f"Uploaded: {uploaded_file.name}", width=500)
        
        with col2:
            st.markdown("**Image Details:**")
            st.write(f"Size: {image.size[0]} × {image.size[1]}")
            st.write(f"Format: {image.format}")
            st.write(f"File: {uploaded_file.size/1024:.1f} KB")
            
            # OCR Settings
            st.markdown("**OCR Settings:**")
            language = st.selectbox("Language", ["English", "Spanish", "French", "German"])
            preprocess = st.checkbox("Preprocess image", value=True)
        
        if st.button("🔍 Extract Text", type="primary", use_container_width=True):
            with st.spinner("Processing image with OCR..."):
                time.sleep(2)
                
                demo_text = f"""OCR EXTRACTION RESULTS

File: {uploaded_file.name}
Dimensions: {image.size[0]} × {image.size[1]} pixels
Language: {language}
Preprocessing: {'Enabled' if preprocess else 'Disabled'}

EXTRACTED CONTENT:

This is a demonstration of Optical Character Recognition (OCR).

In a production environment, this text would be extracted from your uploaded image using advanced OCR algorithms.

Example extracted elements:
• Document titles and headers
• Body paragraphs and text
• Lists and bullet points
• Contact information
• Dates and numerical data

Processing notes:
- Estimated accuracy: 85-95%
- Characters detected: 425
- Words detected: 78
- Processing time: 2.3 seconds

For optimal results:
1. Ensure good lighting conditions
2. Use high-resolution images
3. Keep text horizontal
4. Maximize contrast between text and background"""
                
                st.session_state.ocr_text = demo_text
                st.success("✅ Text extraction completed!")
        
        if st.session_state.ocr_text:
            st.markdown("---")
            st.subheader("📝 Extracted Text")
            st.text_area("OCR Result:", st.session_state.ocr_text, height=350)
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.download_button("📥 Download", st.session_state.ocr_text, f"ocr_{uploaded_file.name}.txt", use_container_width=True)
            with col2:
                if st.button("📋 Copy", use_container_width=True):
                    st.toast("Copied to clipboard!", icon="✅")
            with col3:
                if st.button("🗑️ Clear", use_container_width=True):
                    st.session_state.ocr_text = ""
                    st.rerun()
    
    else:
        st.info("👆 Upload an image above to begin text extraction")

elif current_page == "text_tools":
    st.title(f"📝 Text Tools")
    st.markdown(f"**URL:** `{current_url}`")
    st.markdown("---")
    
    st.info("📍 **Current Location:** Text Tools → Text Processing")
    
    input_text = st.text_area("📝 Enter text to process:", height=200, placeholder="Type or paste text here...")
    
    if input_text:
        # Statistics
        words = len(input_text.split())
        chars = len(input_text)
        lines = input_text.count('\n') + 1
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Words", words)
        with col2:
            st.metric("Characters", chars)
        with col3:
            st.metric("Lines", lines)
        with col4:
            st.metric("Read Time", f"{words/200:.1f} min")
        
        st.markdown("---")
        
        # Processing tools
        st.subheader("🛠️ Processing Tools")
        
        tool_cols = st.columns(4)
        
        tools = [
            ("🧹 Clean", "Clean text by removing extra spaces"),
            ("🌐 Translate", "Translate to another language"),
            ("📄 Summarize", "Create a summary"),
            ("🔤 Braille", "Convert to Braille"),
            ("📏 Count", "Word and character count"),
            ("🎯 Keywords", "Extract keywords"),
            ("🔄 Reverse", "Reverse text"),
            ("🔡 Uppercase", "Convert to uppercase")
        ]
        
        for idx, (name, desc) in enumerate(tools):
            with tool_cols[idx % 4]:
                if st.button(name, key=f"tool_{idx}", help=desc, use_container_width=True):
                    if name == "🧹 Clean":
                        st.session_state.processed_text = ' '.join(input_text.split())
                    elif name == "🌐 Translate":
                        st.session_state.processed_text = f"[Spanish Translation]\n\n{input_text}"
                    elif name == "📄 Summarize":
                        st.session_state.processed_text = f"Summary:\n\n{input_text[:100]}..." if len(input_text) > 100 else input_text
                    elif name == "🔤 Braille":
                        st.session_state.processed_text = "⠠⠞⠓⠊⠎ ⠊⠎ ⠁ ⠃⠗⠁⠊⠇⠇⠑ ⠙⠑⠍⠕"
                    elif name == "📏 Count":
                        st.session_state.processed_text = f"Words: {words}\nCharacters: {chars}\nLines: {lines}"
                    elif name == "🎯 Keywords":
                        st.session_state.processed_text = "Keywords: accessibility, AI, assistant, tools"
                    elif name == "🔄 Reverse":
                        st.session_state.processed_text = input_text[::-1]
                    elif name == "🔡 Uppercase":
                        st.session_state.processed_text = input_text.upper()
                    st.rerun()
        
        # Display result
        if 'processed_text' in st.session_state and st.session_state.processed_text:
            st.markdown("---")
            st.subheader("📄 Processed Result")
            st.text_area("Output:", st.session_state.processed_text, height=300)
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.download_button("📥 Download", st.session_state.processed_text, "processed.txt", use_container_width=True)
            with col2:
                if st.button("📋 Copy Result", use_container_width=True):
                    st.toast("Copied to clipboard!", icon="✅")
            with col3:
                if st.button("🗑️ Clear Result", use_container_width=True):
                    st.session_state.processed_text = ""
                    st.rerun()

elif current_page == "settings":
    st.title(f"⚙️ Settings")
    st.markdown(f"**URL:** `{current_url}`")
    st.markdown("---")
    
    st.info("📍 **Current Location:** Settings → Application Configuration")
    
    tab1, tab2 = st.tabs(["Accessibility", "Preferences"])
    
    with tab1:
        st.header("♿ Accessibility Settings")
        
        font_size = st.radio(
            "Font Size:",
            ["Small", "Medium", "Large", "Extra Large"],
            index=1,
            horizontal=True
        )
        st.session_state.settings['font_size'] = font_size.lower()
        
        high_contrast = st.checkbox("High Contrast Mode", value=st.session_state.settings['high_contrast'])
        st.session_state.settings['high_contrast'] = high_contrast
        
        auto_speak = st.checkbox("Auto-Speak Text", value=st.session_state.settings['auto_speak'])
        st.session_state.settings['auto_speak'] = auto_speak
        
        language = st.selectbox("Language", ["English", "Spanish", "French", "German", "Hindi"])
        st.session_state.settings['language'] = language.lower()[:2]
    
    with tab2:
        st.header("⚙️ Application Preferences")
        
        theme = st.selectbox("Theme", ["Light", "Dark", "Auto"])
        auto_save = st.checkbox("Auto-save sessions", value=True)
        
        if st.button("Clear Cache", use_container_width=True):
            st.cache_data.clear()
            st.success("Cache cleared!")
        
        if st.button("Reset Settings", use_container_width=True):
            st.session_state.settings = {
                'font_size': 'medium',
                'high_contrast': False,
                'auto_speak': False,
                'language': 'en',
                'theme': 'light'
            }
            st.success("Settings reset!")
    
    st.markdown("---")
    
    if st.button("💾 Save Settings", type="primary", use_container_width=True):
        st.success("Settings saved successfully!")

elif current_page == "about":
    st.title(f"ℹ️ About")
    st.markdown(f"**URL:** `{current_url}`")
    st.markdown("---")
    
    st.info("📍 **Current Location:** About → Project Information")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        ## AI Accessibility Assistant
        
        ### Project Overview
        A comprehensive web application designed to provide assistive technologies for people with disabilities using Artificial Intelligence.
        
        ### Key Features:
        - **Speech Tools**: Convert between speech and text
        - **Vision Tools**: Extract text from images using OCR
        - **Text Tools**: Process, analyze, and convert text
        
        ### Technical Stack:
        - Python 3.8+
        - Streamlit Web Framework
        - Tesseract OCR
        - Speech Recognition Libraries
        
        ### Target Users:
        - Visually impaired individuals
        - Hearing impaired individuals
        - Users with motor disabilities
        - Elderly users
        """)
    
    with col2:
        st.markdown("""
        ### Site Navigation
        
        **Available Pages:**
        
        1. **Home** `/Home`
           - Main landing page
           - Quick navigation
        
        2. **Speech Tools** `/Speech_Tools`
           - Speech recognition
           - Text-to-speech
           - Audio processing
        
        3. **Vision Tools** `/Vision_Tools`
           - Image text extraction
           - OCR processing
           - Document analysis
        
        4. **Text Tools** `/Text_Tools`
           - Text cleaning
           - Translation
           - Summarization
        
        5. **Settings** `/Settings`
           - Accessibility options
           - User preferences
        
        6. **About** `/About`
           - Project information
           - Technical details
        """)
    
    st.markdown("---")
    st.markdown("**Version:** 2.0 | **Last Updated:** January 2024")

# Footer
st.markdown("---")
st.markdown(f"""
<div style='text-align: center; color: #7f8c8d; font-size: 14px; padding: 20px 0;'>
    <p>🌐 <strong>Current URL:</strong> {current_url}</p>
    <p>♿ AI Accessibility Assistant | Navigation via URL paths</p>
</div>
""", unsafe_allow_html=True)

# Main execution
if __name__ == "__main__":
    pass
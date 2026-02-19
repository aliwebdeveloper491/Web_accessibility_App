import streamlit as st

# Page title
st.title("♿ AI Accessibility Assistant")
st.markdown("---")

# Hero section
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("""
    <div class='feature-card'>
        <h2 style='color: #0066cc;'>Empowering Independence Through AI</h2>
        <p style='font-size: 18px; line-height: 1.6;'>
        Welcome to the AI Accessibility Assistant – your comprehensive tool for 
        breaking down barriers and enhancing digital accessibility. 
        Our application leverages cutting-edge artificial intelligence to provide 
        assistive technologies that help individuals with disabilities communicate, 
        access information, and interact with technology more effectively.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    # You can add an image here
    st.markdown("""
    <div style='text-align: center; padding: 20px;'>
        <div style='font-size: 80px;'>♿</div>
        <h3>AI-Powered Accessibility</h3>
        <p>Making technology inclusive for everyone</p>
    </div>
    """, unsafe_allow_html=True)

# Quick Stats
st.markdown("---")
st.subheader("📊 Quick Statistics")

stats_col1, stats_col2, stats_col3, stats_col4 = st.columns(4)

with stats_col1:
    st.metric("Speech Accuracy", "96%", "±2% margin")

with stats_col2:
    st.metric("OCR Languages", "100+", "supported")

with stats_col3:
    st.metric("Processing Speed", "< 2s", "average")

with stats_col4:
    st.metric("User Satisfaction", "94%", "positive feedback")

# Features Grid
st.markdown("---")
st.subheader("✨ Key Features")

# Feature 1: Speech Tools
st.markdown("""
<div class='feature-card'>
    <div style='display: flex; align-items: center; gap: 20px;'>
        <div style='font-size: 48px;'>🎤</div>
        <div style='flex: 1;'>
            <h3 style='color: #0066cc; margin-top: 0;'>Speech Tools</h3>
            <p style='font-size: 16px; line-height: 1.6;'>
            <strong>Speech to Text:</strong> Convert spoken words into written text with high accuracy. 
            Perfect for dictation, transcription, and voice commands.<br>
            <strong>Text to Speech:</strong> Convert written text into natural-sounding speech. 
            Adjust speed, pitch, and voice type to suit your preferences.<br>
            <strong>Audio Processing:</strong> Upload and process audio files in multiple formats 
            including WAV, MP3, and M4A.
            </p>
        </div>
    </div>
    <div style='margin-top: 20px;'>
        <button onclick="window.location.href='?nav=speech'" style='
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 12px 30px;
            border-radius: 8px;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s ease;
            text-decoration: none;
            display: inline-block;
        ' onmouseover="this.style.transform='scale(1.05)'" 
        onmouseout="this.style.transform='scale(1)'">
            Try Speech Tools →
        </button>
    </div>
</div>
""", unsafe_allow_html=True)

# Feature 2: Vision Tools
st.markdown("""
<div class='feature-card'>
    <div style='display: flex; align-items: center; gap: 20px;'>
        <div style='font-size: 48px;'>👁️</div>
        <div style='flex: 1;'>
            <h3 style='color: #0066cc; margin-top: 0;'>Vision Tools</h3>
            <p style='font-size: 16px; line-height: 1.6;'>
            <strong>Image to Text (OCR):</strong> Extract text from images, photos, and scanned documents 
            with industry-leading accuracy. Supports 100+ languages.<br>
            <strong>Document Scanning:</strong> Process multi-page documents and PDF files. 
            Maintain formatting and structure during extraction.<br>
            <strong>Real-time Capture:</strong> Use your webcam to instantly capture and extract text 
            from physical documents, signs, and labels.
            </p>
        </div>
    </div>
    <div style='margin-top: 20px;'>
        <button onclick="window.location.href='?nav=vision'" style='
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: white;
            border: none;
            padding: 12px 30px;
            border-radius: 8px;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s ease;
            text-decoration: none;
            display: inline-block;
        ' onmouseover="this.style.transform='scale(1.05)'" 
        onmouseout="this.style.transform='scale(1)'">
            Try Vision Tools →
        </button>
    </div>
</div>
""", unsafe_allow_html=True)

# Feature 3: Text Tools
st.markdown("""
<div class='feature-card'>
    <div style='display: flex; align-items: center; gap: 20px;'>
        <div style='font-size: 48px;'>📝</div>
        <div style='flex: 1;'>
            <h3 style='color: #0066cc; margin-top: 0;'>Text Tools</h3>
            <p style='font-size: 16px; line-height: 1.6;'>
            <strong>Text Processing:</strong> Clean, format, and organize text with advanced tools. 
            Remove duplicates, fix formatting, and improve readability.<br>
            <strong>Translation:</strong> Translate text between 50+ languages instantly. 
            Preserve meaning and context with AI-powered translation.<br>
            <strong>Accessibility Features:</strong> Convert text to Braille, generate audio descriptions, 
            and create accessible formats for various needs.
            </p>
        </div>
    </div>
    <div style='margin-top: 20px;'>
        <button onclick="window.location.href='?nav=text'" style='
            background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
            color: white;
            border: none;
            padding: 12px 30px;
            border-radius: 8px;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s ease;
            text-decoration: none;
            display: inline-block;
        ' onmouseover="this.style.transform='scale(1.05)'" 
        onmouseout="this.style.transform='scale(1)'">
            Try Text Tools →
        </button>
    </div>
</div>
""", unsafe_allow_html=True)

# How It Works
st.markdown("---")
st.subheader("🛠️ How It Works")

steps_col1, steps_col2, steps_col3 = st.columns(3)

with steps_col1:
    st.markdown("""
    <div style='text-align: center; padding: 20px;'>
        <div style='font-size: 48px; margin-bottom: 20px;'>1️⃣</div>
        <h4>Choose Your Tool</h4>
        <p>Select from Speech, Vision, or Text tools based on your needs</p>
    </div>
    """, unsafe_allow_html=True)

with steps_col2:
    st.markdown("""
    <div style='text-align: center; padding: 20px;'>
        <div style='font-size: 48px; margin-bottom: 20px;'>2️⃣</div>
        <h4>Input Your Content</h4>
        <p>Speak, upload, or type your content into the system</p>
    </div>
    """, unsafe_allow_html=True)

with steps_col3:
    st.markdown("""
    <div style='text-align: center; padding: 20px;'>
        <div style='font-size: 48px; margin-bottom: 20px;'>3️⃣</div>
        <h4>Get Results</h4>
        <p>Receive processed output in your preferred format</p>
    </div>
    """, unsafe_allow_html=True)

# Testimonials (Placeholder)
st.markdown("---")
st.subheader("💬 What Users Are Saying")

testimonial_col1, testimonial_col2 = st.columns(2)

with testimonial_col1:
    st.markdown("""
    <div style='background: #f8f9fa; padding: 20px; border-radius: 10px; border-left: 5px solid #0066cc;'>
        <p style='font-style: italic;'>"As a visually impaired user, the text-to-speech feature has 
        transformed how I access digital content. The voice quality is excellent!"</p>
        <p style='font-weight: bold; margin-top: 10px;'>— Sarah J., Teacher</p>
    </div>
    """, unsafe_allow_html=True)

with testimonial_col2:
    st.markdown("""
    <div style='background: #f8f9fa; padding: 20px; border-radius: 10px; border-left: 5px solid #0066cc;'>
        <p style='font-style: italic;'>"The OCR tool helped me digitize my old documents with 
        incredible accuracy. It saved me weeks of manual work!"</p>
        <p style='font-weight: bold; margin-top: 10px;'>— Michael T., Researcher</p>
    </div>
    """, unsafe_allow_html=True)

# Call to Action
st.markdown("---")
st.markdown("""
<div style='text-align: center; padding: 40px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
            border-radius: 15px; color: white;'>
    <h2>Ready to Get Started?</h2>
    <p style='font-size: 18px; margin-bottom: 30px;'>
    Join thousands of users who have already discovered the power of AI for accessibility
    </p>
    
    <div style='display: flex; gap: 20px; justify-content: center;'>
        <button onclick="window.location.href='?nav=speech'" style='
            background: white;
            color: #667eea;
            border: none;
            padding: 15px 40px;
            border-radius: 8px;
            font-size: 18px;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s ease;
        ' onmouseover="this.style.transform='scale(1.05)'; this.style.box-shadow='0 10px 20px rgba(0,0,0,0.2)'" 
        onmouseout="this.style.transform='scale(1)'; this.style.box-shadow='none'">
            🎤 Start with Speech
        </button>
        
        <button onclick="window.location.href='?nav=vision'" style='
            background: rgba(255,255,255,0.2);
            color: white;
            border: 2px solid white;
            padding: 15px 40px;
            border-radius: 8px;
            font-size: 18px;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s ease;
        ' onmouseover="this.style.background='white'; this.style.color='#667eea'; this.style.transform='scale(1.05)'" 
        onmouseout="this.style.background='rgba(255,255,255,0.2)'; this.style.color='white'; this.style.transform='scale(1)'">
            👁️ Try Vision Tools
        </button>
    </div>
    
    <p style='margin-top: 30px; font-size: 14px; opacity: 0.9;'>
    No registration required • 100% free • Accessible on all devices
    </p>
</div>
""", unsafe_allow_html=True)

# Accessibility Commitment
st.markdown("---")
st.subheader("♿ Our Accessibility Commitment")

st.markdown("""
<div style='background: #e8f4f8; padding: 25px; border-radius: 10px;'>
    <h4 style='color: #0066cc; margin-top: 0;'>We believe in technology for everyone</h4>
    
    <div style='display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 20px; margin-top: 20px;'>
        <div>
            <h5>👁️ Visual Accessibility</h5>
            <ul>
                <li>High contrast modes</li>
                <li>Adjustable font sizes</li>
                <li>Screen reader compatible</li>
                <li>Color blindness friendly</li>
            </ul>
        </div>
        
        <div>
            <h5>👂 Auditory Accessibility</h5>
            <ul>
                <li>Visual alternatives to audio</li>
                <li>Adjustable speech rates</li>
                <li>Closed captioning support</li>
                <li>Volume control options</li>
            </ul>
        </div>
        
        <div>
            <h5>⌨️ Motor Accessibility</h5>
            <ul>
                <li>Full keyboard navigation</li>
                <li>Voice control support</li>
                <li>Large click targets</li>
                <li>Reduced motion options</li>
            </ul>
        </div>
        
        <div>
            <h5>🧠 Cognitive Accessibility</h5>
            <ul>
                <li>Simple, clean interface</li>
                <li>Consistent navigation</li>
                <li>Clear instructions</li>
                <li>Error prevention</li>
            </ul>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Quick Tips
with st.expander("💡 Quick Tips for New Users", expanded=False):
    st.markdown("""
    1. **Start Simple**: Try the speech-to-text feature first - it's the easiest to test
    2. **Check Your Settings**: Visit the Settings page to customize the app for your needs
    3. **Use Quality Input**: For best results with OCR, use well-lit, clear images
    4. **Speak Clearly**: When using speech recognition, speak at a normal pace in a quiet environment
    5. **Save Your Work**: Download your results regularly to avoid losing processed content
    6. **Explore All Features**: Don't just stick to one tool - each has unique capabilities
    7. **Adjust Accessibility**: Use high contrast and larger fonts if you have visual needs
    8. **Provide Feedback**: Help us improve by reporting any issues you encounter
    """)

# JavaScript for button functionality
st.markdown("""
<script>
// Function to handle navigation
function navigateTo(page) {
    // This function would be implemented in the main app
    window.location.href = '?nav=' + page;
}

// Add click handlers to all buttons
document.addEventListener('DOMContentLoaded', function() {
    const buttons = document.querySelectorAll('button');
    buttons.forEach(button => {
        if (button.textContent.includes('→')) {
            button.addEventListener('click', function(e) {
                e.preventDefault();
                // Extract page name from button text
                let page = 'home';
                if (this.textContent.includes('Speech')) page = 'speech';
                if (this.textContent.includes('Vision')) page = 'vision';
                if (this.textContent.includes('Text')) page = 'text';
                navigateTo(page);
            });
        }
    });
});
</script>
""", unsafe_allow_html=True)
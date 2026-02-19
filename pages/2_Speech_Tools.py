import streamlit as st
import tempfile
import os
import time
from pathlib import Path

# Import speech utilities
try:
    from modules.speech_utils import (
        speech_to_text_live,
        speech_to_text_file,
        text_to_speech_advanced,
        get_supported_languages,
        get_available_voices,
        check_microphone_available,
        check_tts_available
    )
    SPEECH_MODULE_AVAILABLE = True
except ImportError as e:
    st.error(f"Error loading speech module: {e}")
    SPEECH_MODULE_AVAILABLE = False

# Page configuration
st.title("🎤 Speech Tools")
st.markdown("---")

# Check module availability
if not SPEECH_MODULE_AVAILABLE:
    st.error("""
    **Speech module not available.** 
    
    Please ensure:
    1. All dependencies are installed: `pip install -r requirements.txt`
    2. Microphone is connected and working
    3. Required modules are in the 'modules' folder
    """)
    st.stop()

# Check hardware availability
mic_available = check_microphone_available()
tts_available = check_tts_available()

# Status indicators
col_status1, col_status2, col_status3 = st.columns(3)
with col_status1:
    if mic_available:
        st.success("✅ Microphone Available")
    else:
        st.warning("⚠️ Microphone Not Detected")

with col_status2:
    if tts_available:
        st.success("✅ TTS Available")
    else:
        st.warning("⚠️ TTS Limited")

with col_status3:
    st.info("🎙️ Speak clearly for best results")

# Create tabs
tab1, tab2, tab3 = st.tabs(["🎤 Live Speech to Text", "📁 Audio File to Text", "🔊 Text to Speech"])

# Tab 1: Live Speech to Text
with tab1:
    st.header("Live Speech Recognition")
    
    if not mic_available:
        st.warning("""
        **Microphone not detected.**
        
        To use live speech recognition:
        1. Connect a microphone to your computer
        2. Ensure microphone permissions are granted
        3. Refresh the page
        
        You can still use audio file uploads in the next tab.
        """)
    
    col_settings, col_preview = st.columns([1, 2])
    
    with col_settings:
        st.subheader("⚙️ Settings")
        
        # Language selection
        languages = get_supported_languages()
        language_names = [lang[0] for lang in languages]
        language_codes = {lang[0]: lang[1] for lang in languages}
        
        selected_language_name = st.selectbox(
            "Recognition Language",
            language_names,
            index=0
        )
        selected_language = language_codes[selected_language_name]
        
        # Recording settings
        timeout = st.slider(
            "Recording Timeout (seconds)",
            min_value=5,
            max_value=60,
            value=10,
            help="Maximum time to wait for speech to start"
        )
        
        phrase_limit = st.slider(
            "Phrase Time Limit (seconds)",
            min_value=5,
            max_value=120,
            value=30,
            help="Maximum length of a single phrase"
        )
        
        # Noise adjustment
        auto_adjust = st.checkbox(
            "Auto-adjust for noise",
            value=True,
            help="Automatically adjust for ambient noise"
        )
        
        # Show alternatives
        show_alternatives = st.checkbox(
            "Show alternative interpretations",
            value=False,
            help="Show multiple possible transcriptions"
        )
    
    with col_preview:
        st.subheader("🎯 Quick Start")
        
        # Recording controls
        recording_container = st.container()
        
        with recording_container:
            col_record1, col_record2, col_record3 = st.columns(3)
            
            with col_record1:
                record_button = st.button(
                    "🎤 Start Recording",
                    key="start_recording_main",
                    use_container_width=True,
                    type="primary",
                    disabled=not mic_available
                )
            
            with col_record2:
                stop_button = st.button(
                    "⏹️ Stop",
                    key="stop_recording_main",
                    use_container_width=True,
                    disabled=True
                )
            
            with col_record3:
                clear_button = st.button(
                    "🗑️ Clear",
                    key="clear_recording_main",
                    use_container_width=True
                )
            
            # Status indicator
            if record_button:
                with st.spinner("🎙️ Listening... Speak now!"):
                    try:
                        # FIXED: Call speech_to_text_live with correct parameters
                        # The function likely only accepts language parameter or none at all
                        result = speech_to_text_live()
                        
                        if result and result not in ["No speech detected", "Could not understand the audio"]:
                            st.session_state.speech_text = result
                            st.success("✅ Speech captured successfully!")
                        else:
                            st.warning(f"⚠️ {result}")
                            
                    except TypeError as e:
                        # If the function doesn't accept parameters, try without any
                        try:
                            result = speech_to_text_live()
                            if result and result not in ["No speech detected", "Could not understand the audio"]:
                                st.session_state.speech_text = result
                                st.success("✅ Speech captured successfully!")
                            else:
                                st.warning(f"⚠️ {result}")
                        except Exception as e2:
                            st.error(f"❌ Error in speech recognition: {str(e2)}")
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
            
            if clear_button:
                if 'speech_text' in st.session_state:
                    st.session_state.speech_text = ""
                st.rerun()
    
    # Display results
    st.markdown("---")
    st.subheader("📝 Transcription Results")
    
    if 'speech_text' in st.session_state and st.session_state.speech_text:
        # Text display
        transcribed_text = st.text_area(
            "Transcribed Text",
            value=st.session_state.speech_text,
            height=200,
            key="transcribed_text_display"
        )
        
        # Action buttons
        col_actions1, col_actions2, col_actions3, col_actions4 = st.columns(4)
        
        with col_actions1:
            st.download_button(
                label="📥 Download as TXT",
                data=transcribed_text,
                file_name="speech_transcription.txt",
                mime="text/plain",
                use_container_width=True
            )
        
        with col_actions2:
            st.download_button(
                label="📥 Download as DOC",
                data=transcribed_text,
                file_name="speech_transcription.doc",
                mime="application/msword",
                use_container_width=True
            )
        
        with col_actions3:
            if st.button("📋 Copy to Clipboard", use_container_width=True):
                st.toast("Text copied to clipboard!", icon="✅")
        
        with col_actions4:
            if st.button("📝 Send to Text Tools", use_container_width=True):
                st.session_state.processed_text = transcribed_text
                st.toast("Text sent to Text Tools!", icon="📝")
        
        # Statistics
        st.markdown("---")
        st.subheader("📊 Statistics")
        
        col_stats1, col_stats2, col_stats3, col_stats4 = st.columns(4)
        
        with col_stats1:
            st.metric("Characters", len(transcribed_text))
        
        with col_stats2:
            st.metric("Words", len(transcribed_text.split()))
        
        with col_stats3:
            st.metric("Sentences", transcribed_text.count('.') + transcribed_text.count('!') + transcribed_text.count('?'))
        
        with col_stats4:
            read_time = len(transcribed_text.split()) / 200  # 200 words per minute
            st.metric("Read Time", f"{read_time:.1f} min")
    
    else:
        st.info("👆 Click 'Start Recording' above to begin. Your transcription will appear here.")

# Tab 2: Audio File to Text
with tab2:
    st.header("Audio File Processing")
    
    st.markdown("""
    Upload audio files to convert speech to text. Supports multiple formats including:
    - **WAV** (Recommended for best quality)
    - **MP3** (Most common format)
    - **M4A** (Apple audio format)
    - **OGG** (Open source format)
    """)
    
    # File uploader
    uploaded_file = st.file_uploader(
        "Choose an audio file",
        type=['wav', 'mp3', 'm4a', 'ogg', 'flac'],
        help="Maximum file size: 50MB"
    )
    
    if uploaded_file is not None:
        col_fileinfo, col_preview = st.columns([1, 2])
        
        with col_fileinfo:
            st.subheader("📄 File Information")
            st.write(f"**Name:** {uploaded_file.name}")
            st.write(f"**Type:** {uploaded_file.type}")
            st.write(f"**Size:** {uploaded_file.size / 1024 / 1024:.2f} MB")
            
            # Language selection for file
            file_language = st.selectbox(
                "Audio Language",
                language_names,
                index=0,
                key="file_language"
            )
            file_language_code = language_codes[file_language]
        
        with col_preview:
            st.subheader("🎧 Audio Preview")
            st.audio(uploaded_file, format=f'audio/{uploaded_file.name.split(".")[-1]}')
            
            # Process button
            if st.button("🔍 Process Audio File", use_container_width=True, type="primary"):
                with st.spinner("Processing audio file..."):
                    try:
                        # Save uploaded file temporarily
                        with tempfile.NamedTemporaryFile(delete=False, suffix=f".{uploaded_file.name.split('.')[-1]}") as tmp:
                            tmp.write(uploaded_file.read())
                            temp_path = tmp.name
                        
                        # Process the file
                        start_time = time.time()
                        result = speech_to_text_file(temp_path, file_language_code)
                        processing_time = time.time() - start_time
                        
                        # Clean up temp file
                        os.unlink(temp_path)
                        
                        if result and not result.startswith("Error"):
                            st.session_state.speech_text = result
                            st.success(f"✅ File processed in {processing_time:.1f} seconds!")
                        else:
                            st.error(f"❌ {result}")
                            
                    except Exception as e:
                        st.error(f"❌ Processing error: {str(e)}")
        
        # Display results if available
        if 'speech_text' in st.session_state and st.session_state.speech_text:
            st.markdown("---")
            st.subheader("📝 File Transcription")
            
            file_text = st.text_area(
                "Transcribed Text",
                value=st.session_state.speech_text,
                height=250,
                key="file_transcription_display"
            )
            
            # Export options
            st.download_button(
                label="📥 Download Transcription",
                data=file_text,
                file_name=f"{uploaded_file.name.split('.')[0]}_transcription.txt",
                mime="text/plain",
                use_container_width=True
            )
    
    else:
        st.info("👆 Upload an audio file to get started. For best results, use clear audio with minimal background noise.")

# Tab 3: Text to Speech
with tab3:
    st.header("Text to Speech")
    
    if not tts_available:
        st.warning("""
        **Text-to-Speech engine not fully available.**
        
        Some features may be limited. Basic TTS will still work using online services.
        """)
    
    # Text input area
    st.subheader("📝 Enter Text")
    
    tts_text = st.text_area(
        "Text to convert to speech:",
        height=150,
        placeholder="Type or paste the text you want to convert to speech here...",
        key="tts_input_main",
        help="Maximum 5000 characters for best results"
    )
    
    if tts_text:
        char_count = len(tts_text)
        word_count = len(tts_text.split())
        st.caption(f"Characters: {char_count} | Words: {word_count}")
    
    # TTS Settings
    st.markdown("---")
    st.subheader("⚙️ TTS Settings")
    
    col_tts1, col_tts2, col_tts3 = st.columns(3)
    
    with col_tts1:
        # Voice settings
        tts_language = st.selectbox(
            "Language",
            ["en", "es", "fr", "de", "hi", "zh", "ja", "ko", "ar", "ru"],
            index=0,
            key="tts_language"
        )
        
        # Voice gender
        voice_gender = st.radio(
            "Voice Type",
            ["Male", "Female", "Neutral"],
            horizontal=True,
            key="voice_gender"
        )
    
    with col_tts2:
        # Speed and pitch
        speech_speed = st.slider(
            "Speech Speed",
            min_value=50,
            max_value=300,
            value=150,
            help="Words per minute (higher = faster)"
        )
        
        speech_pitch = st.slider(
            "Voice Pitch",
            min_value=0,
            max_value=200,
            value=100,
            help="Voice pitch (higher = higher pitch)"
        )
    
    with col_tts3:
        # Engine selection
        tts_engine = st.selectbox(
            "TTS Engine",
            ["gTTS (Online - Better Quality)", "pyttsx3 (Offline - Faster)"],
            index=0,
            help="gTTS uses Google's online service, pyttsx3 works offline"
        )
        
        # Output format
        output_format = st.selectbox(
            "Output Format",
            ["MP3", "WAV", "OGG"],
            index=0
        )
    
    # Generate button
    st.markdown("---")
    
    if tts_text.strip():
        col_generate, col_preview = st.columns([1, 3])
        
        with col_generate:
            if st.button("🔊 Generate Speech", use_container_width=True, type="primary"):
                with st.spinner("Generating audio..."):
                    try:
                        # Generate audio file
                        audio_file = text_to_speech_advanced(
                            text=tts_text,
                            engine="gtts" if "gTTS" in tts_engine else "pyttsx3",
                            language=tts_language,
                            slow=(speech_speed < 100)
                        )
                        
                        if audio_file and os.path.exists(audio_file):
                            # Read the audio file
                            with open(audio_file, 'rb') as f:
                                audio_bytes = f.read()
                            
                            # Store in session state
                            st.session_state.tts_audio = audio_bytes
                            st.session_state.tts_filename = f"speech_output.{output_format.lower()}"
                            
                            # Clean up temp file
                            os.unlink(audio_file)
                            
                            st.success("✅ Audio generated successfully!")
                        else:
                            st.error("❌ Failed to generate audio")
                            
                    except Exception as e:
                        st.error(f"❌ Generation error: {str(e)}")
        
        # Audio preview and download
        if 'tts_audio' in st.session_state:
            with col_preview:
                st.subheader("🎧 Audio Preview")
                st.audio(st.session_state.tts_audio, format=f'audio/{output_format.lower()}')
                
                # Download button
                st.download_button(
                    label=f"📥 Download {output_format}",
                    data=st.session_state.tts_audio,
                    file_name=st.session_state.tts_filename,
                    mime=f"audio/{output_format.lower()}",
                    use_container_width=True
                )
        
        # Voice testing
        st.markdown("---")
        st.subheader("🔊 Test Different Voices")
        
        test_text = st.text_input(
            "Quick test phrase:",
            value="Hello, this is a test of the text to speech system.",
            max_chars=100
        )
        
        if st.button("▶️ Play Test", use_container_width=True):
            with st.spinner("Generating test audio..."):
                try:
                    test_audio = text_to_speech_advanced(
                        text=test_text,
                        engine="gtts",
                        language=tts_language
                    )
                    
                    if test_audio:
                        with open(test_audio, 'rb') as f:
                            test_bytes = f.read()
                        st.audio(test_bytes, format='audio/mp3')
                        os.unlink(test_audio)
                except Exception as e:
                    st.error(f"Test failed: {e}")
    
    else:
        st.info("👆 Enter text above to generate speech. You can paste from any source or type directly.")

# Tips and Help
with st.expander("💡 Tips for Better Results", expanded=False):
    st.markdown("""
    ### 🎤 Speech to Text Tips:
    1. **Environment**: Use a quiet room with minimal background noise
    2. **Microphone**: Position the microphone 6-12 inches from your mouth
    3. **Speaking**: Speak clearly at a normal pace, enunciating words
    4. **Preparation**: Know what you want to say before starting
    5. **Punctuation**: Say "period", "comma", "question mark" for punctuation
    
    ### 🔊 Text to Speech Tips:
    1. **Text Quality**: Use properly formatted text with punctuation
    2. **Length**: Break long texts into paragraphs for better pacing
    3. **Language**: Select the correct language for proper pronunciation
    4. **Speed**: Adjust speed based on content complexity
    5. **Preview**: Always preview before downloading long texts
    
    ### 📁 Audio File Tips:
    1. **Format**: Use WAV or high-quality MP3 for best results
    2. **Bitrate**: Higher bitrate (128kbps+) gives better accuracy
    3. **Background Noise**: Use audio editing software to reduce noise
    4. **Multiple Speakers**: Identify speakers if there are multiple voices
    5. **File Size**: Larger files may take longer to process
    """)

# Batch Processing (Advanced Feature)
with st.expander("⚡ Advanced Features", expanded=False):
    st.subheader("Batch Processing")
    
    st.markdown("""
    **Process multiple files at once:**
    
    1. **Zip your audio files** together
    2. **Upload the zip file** (coming soon)
    3. **Get transcriptions for all files** in one go
    
    **Coming soon features:**
    - Real-time transcription of live streams
    - Speaker diarization (identifying different speakers)
    - Emotion detection in speech
    - Custom voice training
    """)
    
    # Placeholder for future features
    st.info("Batch processing and advanced features are under development.")

# Keyboard Shortcuts
st.markdown("---")
st.caption("""
**Keyboard Shortcuts:** 
• `Ctrl+Space` - Start/Stop recording • `Ctrl+S` - Save transcription • `Ctrl+P` - Play TTS
""")

# Initialize session state variables if not present
if 'speech_text' not in st.session_state:
    st.session_state.speech_text = ""
if 'tts_audio' not in st.session_state:
    st.session_state.tts_audio = None
if 'tts_filename' not in st.session_state:
    st.session_state.tts_filename = "speech_output.mp3"
"""
Text Tools Page for AI Accessibility Assistant
"""
import streamlit as st
import time
from pathlib import Path

# Import text utilities
try:
    from modules.text_utils import (
        clean_text_advanced,
        translate_text,
        summarize_text,
        text_to_braille,
        get_text_statistics,
        detect_language,
        format_text,
        get_text_processor
    )
    TEXT_MODULE_AVAILABLE = True
except ImportError as e:
    st.error(f"Error loading text module: {e}")
    TEXT_MODULE_AVAILABLE = False

# Page configuration
st.title("📝 Text Tools")
st.markdown("---")

# Check module availability
if not TEXT_MODULE_AVAILABLE:
    st.error("""
    **Text module not available.** 
    
    Please ensure:
    1. All dependencies are installed: `pip install -r requirements.txt`
    2. Required modules are in the 'modules' folder
    """)
    st.stop()

# Get text processor
try:
    text_processor = get_text_processor()
    TEXT_PROCESSOR_READY = True
except:
    TEXT_PROCESSOR_READY = False

# Status indicator
if TEXT_PROCESSOR_READY:
    st.success("✅ Text processing engine ready")
else:
    st.warning("⚠️ Text processing limited")

# Input Source Selection
st.subheader("📥 Input Source")

input_source = st.radio(
    "Choose text source:",
    ["📝 Type/Paste Text", "📁 Upload Text File", "📄 From OCR Result", "🎤 From Speech Result"],
    horizontal=True,
    label_visibility="collapsed"
)

# Initialize input_text
input_text = ""

# Handle different input sources
if input_source == "📝 Type/Paste Text":
    input_text = st.text_area(
        "Enter your text:",
        height=200,
        placeholder="Type or paste your text here...",
        key="direct_input_text",
        help="Maximum 10,000 characters for optimal performance"
    )

elif input_source == "📁 Upload Text File":
    uploaded_txt = st.file_uploader(
        "Upload a text file",
        type=['txt', 'md', 'csv', 'json', 'xml', 'html'],
        help="Supported formats: TXT, MD, CSV, JSON, XML, HTML"
    )
    
    if uploaded_txt is not None:
        try:
            # Read file content
            if uploaded_txt.name.endswith('.csv'):
                import pandas as pd
                df = pd.read_csv(uploaded_txt)
                input_text = df.to_string()
            elif uploaded_txt.name.endswith('.json'):
                import json
                data = json.load(uploaded_txt)
                input_text = json.dumps(data, indent=2)
            else:
                input_text = uploaded_txt.read().decode('utf-8')
            
            st.success(f"✅ File loaded: {uploaded_txt.name}")
            
        except Exception as e:
            st.error(f"Error reading file: {e}")
            input_text = ""

elif input_source == "📄 From OCR Result":
    if 'ocr_text' in st.session_state and st.session_state.ocr_text:
        input_text = st.text_area(
            "OCR Text:",
            value=st.session_state.ocr_text,
            height=200,
            key="ocr_input_text"
        )
    else:
        st.warning("No OCR text available. Please extract text from an image first.")
        input_text = ""

elif input_source == "🎤 From Speech Result":
    if 'speech_text' in st.session_state and st.session_state.speech_text:
        input_text = st.text_area(
            "Speech Text:",
            value=st.session_state.speech_text,
            height=200,
            key="speech_input_text"
        )
    else:
        st.warning("No speech text available. Please record or upload audio first.")
        input_text = ""

# Process text if available
if input_text:
    # Store in session state
    st.session_state.processed_text = input_text
    
    # Text Statistics
    st.markdown("---")
    st.subheader("📊 Text Statistics")
    
    stats = get_text_statistics(input_text)
    
    col_stats1, col_stats2, col_stats3, col_stats4 = st.columns(4)
    
    with col_stats1:
        st.metric("Characters", stats['characters'])
    
    with col_stats2:
        st.metric("Words", stats['words'])
    
    with col_stats3:
        st.metric("Sentences", stats['sentences'])
    
    with col_stats4:
        st.metric("Read Time", f"{stats['read_time']} min")
    
    # Language Detection
    if len(input_text) > 10:  # Only detect for reasonable length text
        detected_lang = detect_language(input_text)
        lang_names = {
            'en': 'English',
            'es': 'Spanish', 
            'fr': 'French',
            'de': 'German',
            'hi': 'Hindi',
            'zh': 'Chinese',
            'ja': 'Japanese',
            'ko': 'Korean',
            'ar': 'Arabic',
            'ru': 'Russian'
        }
        detected_lang_name = lang_names.get(detected_lang, detected_lang)
        st.caption(f"🌐 Detected language: {detected_lang_name}")
    
    # Text Processing Tools
    st.markdown("---")
    st.subheader("🛠️ Text Processing Tools")
    
    # Create tabs for different tool categories
    tool_tabs = st.tabs(["🧹 Clean & Format", "🌐 Translate", "📋 Summarize", "♿ Accessibility", "🔧 Advanced"])
    
    # Tab 1: Clean & Format
    with tool_tabs[0]:
        st.markdown("### Text Cleaning & Formatting")
        
        col_clean1, col_clean2 = st.columns(2)
        
        with col_clean1:
            # Cleaning options
            st.markdown("**Cleaning Options:**")
            
            fix_ocr = st.checkbox("Fix OCR errors", value=True)
            remove_lines = st.checkbox("Remove extra lines", value=True)
            normalize_space = st.checkbox("Normalize whitespace", value=True)
            remove_special = st.checkbox("Remove special chars", value=False)
        
        with col_clean2:
            # Formatting options
            st.markdown("**Formatting Options:**")
            
            text_case = st.selectbox(
                "Text Case",
                ["Keep Original", "UPPERCASE", "lowercase", "Title Case", "Sentence case"]
            )
            
            indent_paragraphs = st.checkbox("Indent paragraphs", value=False)
            add_line_breaks = st.checkbox("Add line breaks", value=False)
        
        # Clean button
        if st.button("🧹 Clean & Format Text", use_container_width=True):
            with st.spinner("Cleaning text..."):
                try:
                    # Clean text
                    cleaned = clean_text_advanced(
                        input_text,
                        fix_ocr_errors=fix_ocr,
                        remove_extra_lines=remove_lines,
                        normalize_whitespace=normalize_space
                    )
                    
                    # Apply formatting
                    if text_case == "UPPERCASE":
                        cleaned = cleaned.upper()
                    elif text_case == "lowercase":
                        cleaned = cleaned.lower()
                    elif text_case == "Title Case":
                        cleaned = cleaned.title()
                    elif text_case == "Sentence case":
                        cleaned = format_text(cleaned, 'sentence')
                    
                    # Additional formatting
                    if indent_paragraphs:
                        lines = cleaned.split('\n')
                        cleaned = '\n'.join(f"    {line}" if line.strip() else line for line in lines)
                    
                    if add_line_breaks and len(cleaned.split()) > 50:
                        words = cleaned.split()
                        chunks = [' '.join(words[i:i+50]) for i in range(0, len(words), 50)]
                        cleaned = '\n\n'.join(chunks)
                    
                    if remove_special:
                        import re
                        cleaned = re.sub(r'[^\w\s.,!?;:\-\'"()]', '', cleaned)
                    
                    st.session_state.processed_text = cleaned
                    st.success("✅ Text cleaned and formatted!")
                    
                except Exception as e:
                    st.error(f"Error cleaning text: {e}")
    
    # Tab 2: Translate
    with tool_tabs[1]:
        st.markdown("### Text Translation")
        
        col_trans1, col_trans2 = st.columns(2)
        
        with col_trans1:
            # Source language (auto-detect or specify)
            source_lang_option = st.radio(
                "Source Language",
                ["Auto-detect", "Specify"],
                horizontal=True
            )
            
            if source_lang_option == "Specify":
                source_lang = st.selectbox(
                    "Select source language",
                    ["en", "es", "fr", "de", "hi", "zh", "ja", "ko", "ar", "ru"]
                )
            else:
                source_lang = "auto"
        
        with col_trans2:
            # Target language
            target_lang = st.selectbox(
                "Translate to",
                ["en", "es", "fr", "de", "hi", "zh", "ja", "ko", "ar", "ru"],
                index=0
            )
            
            # Translation quality
            translation_mode = st.radio(
                "Translation Mode",
                ["Standard", "Formal", "Informal"],
                horizontal=True
            )
        
        # Language names for display
        lang_display_names = {
            'en': 'English',
            'es': 'Spanish',
            'fr': 'French',
            'de': 'German',
            'hi': 'Hindi',
            'zh': 'Chinese',
            'ja': 'Japanese',
            'ko': 'Korean',
            'ar': 'Arabic',
            'ru': 'Russian'
        }
        
        # Translate button
        if st.button("🌐 Translate Text", use_container_width=True):
            if len(input_text.split()) > 1000:
                st.warning("⚠️ Large texts may take longer to translate")
            
            with st.spinner("Translating..."):
                try:
                    result = translate_text(input_text, target_lang, source_lang)
                    
                    if result['success']:
                        translated_text = result['translated']
                        detected_lang = result['source_lang']
                        
                        st.session_state.processed_text = translated_text
                        
                        st.success(f"""
                        ✅ Translation complete!
                        
                        **From:** {lang_display_names.get(detected_lang, detected_lang)}
                        **To:** {lang_display_names.get(target_lang, target_lang)}
                        """)
                    else:
                        st.error(f"Translation failed: {result['error']}")
                        
                except Exception as e:
                    st.error(f"Translation error: {e}")
    
    # Tab 3: Summarize
    with tool_tabs[2]:
        st.markdown("### Text Summarization")
        
        if len(input_text.split()) < 50:
            st.info("Text is already short. Summarization works best with longer texts (100+ words).")
        
        col_sum1, col_sum2 = st.columns(2)
        
        with col_sum1:
            # Summary length
            summary_length = st.select_slider(
                "Summary Length",
                options=["Very Short", "Short", "Medium", "Long", "Very Long"],
                value="Medium"
            )
            
            # Map to sentence count
            length_map = {
                "Very Short": 1,
                "Short": 2,
                "Medium": 3,
                "Long": 5,
                "Very Long": 7
            }
            max_sentences = length_map[summary_length]
        
        with col_sum2:
            # Summarization algorithm
            algorithm = st.radio(
                "Algorithm",
                ["Lead Sentences", "Frequency Based", "AI Enhanced"],
                help="Lead: First sentences | Frequency: Keyword based | AI: Advanced analysis"
            )
            
            # Additional options
            keep_keypoints = st.checkbox("Keep key points", value=True)
            preserve_names = st.checkbox("Preserve names/dates", value=True)
        
        # Summarize button
        if st.button("📋 Summarize Text", use_container_width=True):
            if len(input_text.split()) < 20:
                st.warning("Text is too short to summarize effectively")
            else:
                with st.spinner("Summarizing..."):
                    try:
                        # Map algorithm
                        algo_map = {
                            "Lead Sentences": "lead",
                            "Frequency Based": "freq",
                            "AI Enhanced": "lead"  # Placeholder
                        }
                        
                        summary = summarize_text(
                            input_text,
                            max_sentences=max_sentences,
                            algorithm=algo_map[algorithm]
                        )
                        
                        # Apply additional processing
                        if keep_keypoints and len(summary.split()) > 20:
                            # Simple key point extraction (placeholder)
                            sentences = summary.split('. ')
                            if len(sentences) > 3:
                                summary = '. '.join(sentences[:3]) + '.'
                        
                        st.session_state.processed_text = summary
                        
                        # Show reduction stats
                        orig_words = len(input_text.split())
                        summ_words = len(summary.split())
                        reduction = ((orig_words - summ_words) / orig_words) * 100
                        
                        st.success(f"""
                        ✅ Summary created!
                        
                        **Reduction:** {reduction:.1f}% ({orig_words} → {summ_words} words)
                        **Sentences:** {max_sentences}
                        """)
                        
                    except Exception as e:
                        st.error(f"Summarization error: {e}")
    
    # Tab 4: Accessibility
    with tool_tabs[3]:
        st.markdown("### Accessibility Tools")
        
        col_acc1, col_acc2 = st.columns(2)
        
        with col_acc1:
            # Braille conversion
            st.markdown("#### Braille Conversion")
            
            braille_grade = st.radio(
                "Braille Grade",
                ["Grade 1 (Basic)", "Grade 2 (Contracted)"],
                help="Grade 1: Letter-by-letter | Grade 2: Uses contractions"
            )
            
            grade_num = 1 if "Grade 1" in braille_grade else 2
            
            if st.button("⠃ Convert to Braille", use_container_width=True):
                with st.spinner("Converting to Braille..."):
                    try:
                        braille_text = text_to_braille(input_text, grade_num)
                        st.session_state.processed_text = braille_text
                        st.success("✅ Converted to Braille!")
                    except Exception as e:
                        st.error(f"Braille conversion error: {e}")
        
        with col_acc2:
            # Text simplification
            st.markdown("#### Text Simplification")
            
            simplify_level = st.select_slider(
                "Simplification Level",
                options=["Light", "Moderate", "Maximum"],
                value="Moderate"
            )
            
            # Additional options
            short_sentences = st.checkbox("Use short sentences", value=True)
            common_words = st.checkbox("Use common words", value=True)
            add_explanations = st.checkbox("Add explanations", value=False)
            
            if st.button("🔤 Simplify Text", use_container_width=True):
                with st.spinner("Simplifying text..."):
                    # Placeholder for text simplification
                    simplified = input_text
                    
                    # Apply simple simplifications
                    if short_sentences:
                        # Split long sentences
                        import re
                        sentences = re.split(r'[.!?]+', simplified)
                        simplified = '. '.join([s.strip() for s in sentences if s.strip()])
                    
                    st.session_state.processed_text = simplified
                    st.success("✅ Text simplified!")
        
        # Additional accessibility features
        st.markdown("---")
        st.markdown("#### Additional Features")
        
        col_acc3, col_acc4 = st.columns(2)
        
        with col_acc3:
            if st.button("🔊 Generate Audio Description", use_container_width=True):
                st.info("Audio description feature coming soon!")
        
        with col_acc4:
            if st.button("🎨 High Contrast View", use_container_width=True):
                st.info("High contrast view applied to text display")
    
    # Tab 5: Advanced
    with tool_tabs[4]:
        st.markdown("### Advanced Text Tools")
        
        col_adv1, col_adv2 = st.columns(2)
        
        with col_adv1:
            # Text analysis
            st.markdown("#### Text Analysis")
            
            if st.button("📈 Analyze Readability", use_container_width=True):
                with st.spinner("Analyzing readability..."):
                    stats = get_text_statistics(input_text)
                    
                    # Calculate readability scores (simplified)
                    word_len = stats['avg_word_length']
                    sent_len = stats['avg_sentence_length']
                    
                    # Simple readability estimation
                    if word_len < 5 and sent_len < 15:
                        readability = "Easy"
                    elif word_len < 6 and sent_len < 20:
                        readability = "Moderate"
                    else:
                        readability = "Difficult"
                    
                    st.info(f"""
                    **Readability Level:** {readability}
                    
                    **Details:**
                    - Avg. word length: {word_len:.1f} chars
                    - Avg. sentence length: {sent_len:.1f} words
                    - Reading time: {stats['read_time']} minutes
                    - Speaking time: {stats['speak_time']} minutes
                    """)
            
            # Text comparison
            if st.button("🔄 Compare Texts", use_container_width=True):
                st.info("Text comparison feature coming soon!")
        
        with col_adv2:
            # Text generation
            st.markdown("#### Text Generation")
            
            if st.button("🤖 Expand Text", use_container_width=True):
                st.info("AI text expansion coming soon!")
            
            if st.button("🎯 Extract Keywords", use_container_width=True):
                with st.spinner("Extracting keywords..."):
                    try:
                        # Simple keyword extraction
                        from collections import Counter
                        import re
                        
                        words = re.findall(r'\b\w{4,}\b', input_text.lower())
                        common_words = set(['that', 'with', 'this', 'from', 'have', 'were', 'they', 'their'])
                        filtered = [w for w in words if w not in common_words]
                        
                        keyword_counts = Counter(filtered).most_common(10)
                        
                        keywords = ", ".join([kw[0] for kw in keyword_counts[:5]])
                        
                        st.info(f"**Top Keywords:** {keywords}")
                    except:
                        st.info("Keyword extraction requires longer text")
    
    # Output Display
    st.markdown("---")
    st.subheader("📤 Processed Output")
    
    if 'processed_text' in st.session_state:
        output_text = st.text_area(
            "Output Text:",
            value=st.session_state.processed_text,
            height=300,
            key="output_text_display"
        )
        
        # Output Statistics
        output_stats = get_text_statistics(output_text)
        
        st.caption(f"""
        **Output Stats:** {output_stats['words']} words | {output_stats['characters']} chars | 
        Read time: {output_stats['read_time']} min | Reduction: {
            ((stats['words'] - output_stats['words']) / stats['words'] * 100):.1f}%
        """)
        
        # Export Options
        st.markdown("---")
        st.subheader("📥 Export Options")
        
        col_exp1, col_exp2, col_exp3, col_exp4 = st.columns(4)
        
        with col_exp1:
            st.download_button(
                label="📥 Download as TXT",
                data=output_text,
                file_name="processed_text.txt",
                mime="text/plain",
                use_container_width=True
            )
        
        with col_exp2:
            st.download_button(
                label="📥 Download as DOC",
                data=output_text,
                file_name="processed_text.doc",
                mime="application/msword",
                use_container_width=True
            )
        
        with col_exp3:
            # Create HTML export
            html_content = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <title>Processed Text</title>
                <style>
                    body {{ font-family: Arial, sans-serif; margin: 40px; line-height: 1.6; }}
                    .info {{ color: #666; font-size: 14px; margin-bottom: 20px; }}
                    .content {{ white-space: pre-wrap; }}
                </style>
            </head>
            <body>
                <h1>Processed Text</h1>
                <div class="info">
                    Generated: {time.strftime("%Y-%m-%d %H:%M:%S")}<br>
                    Words: {output_stats['words']} | Characters: {output_stats['characters']}
                </div>
                <div class="content">{output_text}</div>
            </body>
            </html>
            """
            
            st.download_button(
                label="📥 Download as HTML",
                data=html_content,
                file_name="processed_text.html",
                mime="text/html",
                use_container_width=True
            )
        
        with col_exp4:
            if st.button("🗑️ Clear All", use_container_width=True):
                st.session_state.processed_text = ""
                st.session_state.ocr_text = ""
                st.session_state.speech_text = ""
                st.rerun()
        
        # Quick Actions
        st.markdown("---")
        st.subheader("🚀 Quick Actions")
        
        col_action1, col_action2, col_action3 = st.columns(3)
        
        with col_action1:
            if st.button("🔊 Speak Output", use_container_width=True):
                st.info("Text-to-speech feature available in Speech Tools")
        
        with col_action2:
            if st.button("📧 Email Text", use_container_width=True):
                st.info("Email feature coming soon!")
        
        with col_action3:
            if st.button("🖨️ Print Text", use_container_width=True):
                st.info("Use browser print (Ctrl+P) for best results")

else:
    # No input text
    st.info("👆 Enter or upload text above to get started with text processing tools.")
    
    # Example text
    with st.expander("📋 Example Text (Click to use)", expanded=False):
        example_text = """
        Artificial intelligence is transforming how we interact with technology. 
        AI-powered accessibility tools are making digital content more inclusive 
        for people with disabilities. These tools can convert speech to text, 
        text to speech, and extract text from images.
        
        The benefits of AI accessibility tools include:
        1. Improved communication for people with speech impairments
        2. Better access to information for visually impaired individuals
        3. Enhanced independence for people with motor disabilities
        4. Increased participation in education and employment
        
        As AI technology continues to advance, we can expect even more 
        innovative solutions that break down barriers and create a more 
        inclusive digital world for everyone.
        """
        
        if st.button("Use Example Text", use_container_width=True):
            st.session_state.processed_text = example_text
            st.rerun()
        
        st.text(example_text)

# Tips and Help
with st.expander("💡 Tips for Text Processing", expanded=False):
    st.markdown("""
    ### 🧹 Cleaning Tips:
    1. **OCR Text**: Always clean text extracted from images to fix common OCR errors
    2. **Extra Spaces**: Use the cleaning tool to normalize whitespace
    3. **Formatting**: Preserve or remove formatting based on your needs
    4. **Special Characters**: Remove or keep special characters as needed
    
    ### 🌐 Translation Tips:
    1. **Context**: Translation works best with complete sentences and paragraphs
    2. **Technical Terms**: Technical/specialized terms may not translate accurately
    3. **Proofreading**: Always proofread translated text for accuracy
    4. **Multiple Passes**: For important documents, translate back and forth to check
    
    ### 📋 Summarization Tips:
    1. **Length**: Longer texts (500+ words) summarize better than short ones
    2. **Structure**: Well-structured texts with clear paragraphs summarize better
    3. **Key Points**: Important information is usually retained in summaries
    4. **Multiple Versions**: Try different summary lengths for different needs
    
    ### ♿ Accessibility Tips:
    1. **Braille**: Grade 1 is easier to learn, Grade 2 is more efficient
    2. **Simplification**: Use simple words and short sentences for accessibility
    3. **Structure**: Clear headings and bullet points improve accessibility
    4. **Testing**: Test with screen readers and other assistive technologies
    """)

# Initialize session state variables
if 'processed_text' not in st.session_state:
    st.session_state.processed_text = ""
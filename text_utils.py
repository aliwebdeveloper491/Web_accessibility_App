"""
Text processing utilities for the AI Accessibility Assistant
"""
import re
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from typing import Dict, Any, List, Optional
import warnings
warnings.filterwarnings('ignore')

# Try to download NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    try:
        nltk.download('punkt', quiet=True)
    except:
        print("Warning: Could not download NLTK data")

class TextProcessor:
    """Main text processing class"""
    
    def __init__(self):
        """Initialize text processor"""
        # Initialize translation engine lazily
        self._translator = None
    
    @property
    def translator(self):
        """Lazy loader for translator"""
        if self._translator is None:
            try:
                from googletrans import Translator
                self._translator = Translator()
            except ImportError:
                print("Warning: googletrans not available for translation")
                self._translator = None
        return self._translator
    
    def clean_text_basic(self, text: str) -> str:
        """
        Basic text cleaning
        
        Args:
            text: Input text
            
        Returns:
            Cleaned text
        """
        if not text:
            return ""
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters but keep basic punctuation
        text = re.sub(r'[^\w\s.,!?;:\-\'"()]', '', text)
        
        return text.strip()
    
    def clean_text_advanced(self, text: str, 
                           fix_ocr_errors: bool = True,
                           remove_extra_lines: bool = True,
                           normalize_whitespace: bool = True) -> str:
        """
        Advanced text cleaning with multiple options
        
        Args:
            text: Input text
            fix_ocr_errors: Whether to fix common OCR errors
            remove_extra_lines: Whether to remove extra line breaks
            normalize_whitespace: Whether to normalize whitespace
            
        Returns:
            Cleaned text
        """
        if not text:
            return ""
        
        cleaned = text
        
        # Fix common OCR errors
        if fix_ocr_errors:
            ocr_replacements = {
                '|': 'I',
                'l': 'I',  # lowercase L to uppercase I
                '0': 'O',  # zero to letter O
                '5': 'S',
                '2': 'Z',
                '1': 'I',
                '£': 'E',
                '€': 'E',
                '¥': 'Y',
                '¢': 'c',
                '©': 'c',
                '®': 'R',
                '™': 'TM',
                '§': 'S',
                '¶': 'P',
                '°': 'o',
                '±': '+',
                '×': 'x',
                '÷': '/',
                '¼': '1/4',
                '½': '1/2',
                '¾': '3/4',
                '¹': '1',
                '²': '2',
                '³': '3',
                'º': 'o',
                'ª': 'a',
                '«': '"',
                '»': '"',
                '‹': '<',
                '›': '>',
                '„': '"',
                '‟': '"',
                '‘': "'",
                '‚': "'",
                '’': "'",
                '‛': "'",
                '“': '"',
                '”': '"',
                '‟': '"',
                '«': '"',
                '»': '"',
                '…': '...',
                '–': '-',
                '—': '-',
                '―': '-',
            }
            
            for wrong, correct in ocr_replacements.items():
                cleaned = cleaned.replace(wrong, correct)
        
        # Remove extra line breaks
        if remove_extra_lines:
            # Replace multiple newlines with single newline
            cleaned = re.sub(r'\n\s*\n+', '\n\n', cleaned)
            # Replace single newlines with space (except after punctuation)
            cleaned = re.sub(r'(?<![.!?])\n', ' ', cleaned)
        
        # Normalize whitespace
        if normalize_whitespace:
            # Remove leading/trailing whitespace from each line
            lines = [line.strip() for line in cleaned.split('\n')]
            # Remove empty lines
            lines = [line for line in lines if line]
            cleaned = '\n'.join(lines)
            
            # Replace multiple spaces with single space
            cleaned = re.sub(r' +', ' ', cleaned)
        
        # Final cleanup
        cleaned = self.clean_text_basic(cleaned)
        
        return cleaned
    
    def translate_text(self, text: str, dest_lang: str = 'en', 
                      src_lang: str = 'auto') -> Dict[str, Any]:
        """
        Translate text to target language
        
        Args:
            text: Text to translate
            dest_lang: Target language code
            src_lang: Source language code
            
        Returns:
            Dictionary with translation results
        """
        if not text.strip():
            return {
                'original': text,
                'translated': text,
                'source_lang': src_lang,
                'dest_lang': dest_lang,
                'success': False,
                'error': 'Empty text'
            }
        
        if self.translator is None:
            # Fallback translation (simple placeholder)
            return {
                'original': text,
                'translated': f"[{dest_lang.upper()} Translation Placeholder]\n{text}",
                'source_lang': src_lang,
                'dest_lang': dest_lang,
                'success': False,
                'error': 'Translation service not available'
            }
        
        try:
            translation = self.translator.translate(text, dest=dest_lang, src=src_lang)
            
            return {
                'original': text,
                'translated': translation.text,
                'source_lang': translation.src,
                'dest_lang': translation.dest,
                'pronunciation': getattr(translation, 'pronunciation', None),
                'success': True,
                'error': None
            }
            
        except Exception as e:
            return {
                'original': text,
                'translated': f"Translation error: {str(e)}",
                'source_lang': src_lang,
                'dest_lang': dest_lang,
                'success': False,
                'error': str(e)
            }
    
    def summarize_text(self, text: str, max_sentences: int = 3,
                      algorithm: str = 'lead') -> str:
        """
        Summarize text
        
        Args:
            text: Text to summarize
            max_sentences: Maximum sentences in summary
            algorithm: 'lead' (lead sentences) or 'freq' (frequency-based)
            
        Returns:
            Summarized text
        """
        if not text.strip():
            return ""
        
        try:
            # Tokenize sentences
            sentences = sent_tokenize(text)
            
            if len(sentences) <= max_sentences:
                return text
            
            if algorithm == 'lead':
                # Take first few sentences
                summary_sentences = sentences[:max_sentences]
            elif algorithm == 'freq':
                # Simple frequency-based summarization
                words = word_tokenize(text.lower())
                
                # Remove stopwords
                try:
                    from nltk.corpus import stopwords
                    stop_words = set(stopwords.words('english'))
                    words = [word for word in words if word.isalnum() and word not in stop_words]
                except:
                    pass
                
                # Calculate word frequencies
                word_freq = {}
                for word in words:
                    word_freq[word] = word_freq.get(word, 0) + 1
                
                # Score sentences
                sentence_scores = []
                for i, sentence in enumerate(sentences):
                    sentence_words = word_tokenize(sentence.lower())
                    score = sum(word_freq.get(word, 0) for word in sentence_words)
                    sentence_scores.append((i, score, sentence))
                
                # Get top sentences
                top_sentences = sorted(sentence_scores, key=lambda x: x[1], reverse=True)[:max_sentences]
                top_sentences = sorted(top_sentences, key=lambda x: x[0])  # Sort by original order
                summary_sentences = [s[2] for s in top_sentences]
            else:
                summary_sentences = sentences[:max_sentences]
            
            return ' '.join(summary_sentences)
            
        except Exception as e:
            print(f"Summarization error: {e}")
            # Fallback: return first few sentences
            sentences = text.split('.')
            return '. '.join(sentences[:max_sentences]) + '.'
    
    def text_to_braille(self, text: str, grade: int = 1) -> str:
        """
        Convert text to Braille
        
        Args:
            text: Input text
            grade: Braille grade (1 or 2)
            
        Returns:
            Braille representation
        """
        # Basic Grade 1 Braille mapping (Unicode)
        grade1_braille = {
            'a': '⠁', 'b': '⠃', 'c': '⠉', 'd': '⠙', 'e': '⠑',
            'f': '⠋', 'g': '⠛', 'h': '⠓', 'i': '⠊', 'j': '⠚',
            'k': '⠅', 'l': '⠇', 'm': '⠍', 'n': '⠝', 'o': '⠕',
            'p': '⠏', 'q': '⠟', 'r': '⠗', 's': '⠎', 't': '⠞',
            'u': '⠥', 'v': '⠧', 'w': '⠺', 'x': '⠭', 'y': '⠽',
            'z': '⠵',
            ' ': ' ',
            '0': '⠴', '1': '⠂', '2': '⠆', '3': '⠒', '4': '⠲',
            '5': '⠢', '6': '⠖', '7': '⠶', '8': '⠦', '9': '⠔',
            ',': '⠂', ';': '⠆', ':': '⠒', '.': '⠲', '!': '⠖',
            '?': '⠦', '(': '⠣', ')': '⠜', '"': '⠠', "'": '⠄',
            '-': '⠤', '/': '⠌', '@': '⠈', '+': '⠬', '=': '⠶',
            '*': '⠔', '#': '⠼'
        }
        
        # Grade 2 Braille has contractions - simplified version
        grade2_braille = grade1_braille.copy()
        # Add some common contractions
        grade2_braille.update({
            'and': '⠯',
            'for': '⠿',
            'of': '⠷',
            'the': '⠮',
            'with': '⠾',
            'ch': '⠡',
            'gh': '⠣',
            'sh': '⠩',
            'th': '⠹',
            'wh': '⠱',
            'ed': '⠫',
            'er': '⠻',
            'ou': '⠳',
            'ow': '⠪',
            'ing': '⠬'
        })
        
        braille_map = grade2_braille if grade == 2 else grade1_braille
        
        # Convert text to lowercase for Braille mapping
        text_lower = text.lower()
        braille_text = []
        i = 0
        
        while i < len(text_lower):
            # Check for Grade 2 contractions (if using grade 2)
            if grade == 2:
                found_contraction = False
                for contraction in ['ing', 'and', 'for', 'the', 'with', 'ch', 'gh', 'sh', 'th', 'wh', 'ed', 'er', 'ou', 'ow']:
                    if text_lower[i:i+len(contraction)] == contraction:
                        braille_text.append(braille_map[contraction])
                        i += len(contraction)
                        found_contraction = True
                        break
                
                if found_contraction:
                    continue
            
            # Single character mapping
            char = text_lower[i]
            braille_text.append(braille_map.get(char, char))
            i += 1
        
        return ''.join(braille_text)
    
    def get_text_statistics(self, text: str) -> Dict[str, Any]:
        """
        Get comprehensive text statistics
        
        Args:
            text: Input text
            
        Returns:
            Dictionary with text statistics
        """
        if not text:
            return {
                'characters': 0,
                'words': 0,
                'sentences': 0,
                'paragraphs': 0,
                'read_time': 0,
                'speak_time': 0,
                'unique_words': 0,
                'avg_word_length': 0,
                'avg_sentence_length': 0
            }
        
        try:
            # Basic counts
            char_count = len(text)
            char_count_no_spaces = len(text.replace(' ', ''))
            
            # Word count
            words = text.split()
            word_count = len(words)
            
            # Sentence count
            sentences = sent_tokenize(text)
            sentence_count = len(sentences)
            
            # Paragraph count
            paragraphs = [p for p in text.split('\n\n') if p.strip()]
            paragraph_count = len(paragraphs)
            
            # Read time (average reading speed: 200-250 words per minute)
            read_time_minutes = word_count / 200  # 200 wpm
            
            # Speak time (average speaking speed: 150 words per minute)
            speak_time_minutes = word_count / 150  # 150 wpm
            
            # Unique words
            unique_words = len(set(word.lower() for word in words))
            
            # Average word length
            avg_word_length = sum(len(word) for word in words) / word_count if word_count > 0 else 0
            
            # Average sentence length (in words)
            avg_sentence_length = word_count / sentence_count if sentence_count > 0 else 0
            
            return {
                'characters': char_count,
                'characters_no_spaces': char_count_no_spaces,
                'words': word_count,
                'sentences': sentence_count,
                'paragraphs': paragraph_count,
                'read_time': round(read_time_minutes, 1),
                'speak_time': round(speak_time_minutes, 1),
                'unique_words': unique_words,
                'avg_word_length': round(avg_word_length, 1),
                'avg_sentence_length': round(avg_sentence_length, 1)
            }
            
        except Exception as e:
            print(f"Text statistics error: {e}")
            # Fallback basic counts
            return {
                'characters': len(text),
                'words': len(text.split()),
                'sentences': 0,
                'paragraphs': 0,
                'read_time': 0,
                'speak_time': 0,
                'unique_words': 0,
                'avg_word_length': 0,
                'avg_sentence_length': 0
            }
    
    def detect_language(self, text: str) -> str:
        """
        Detect language of text (simple implementation)
        
        Args:
            text: Input text
            
        Returns:
            Detected language code
        """
        if not text.strip():
            return 'unknown'
        
        # Simple language detection based on common words
        text_lower = text.lower()
        
        # English common words
        english_words = ['the', 'and', 'is', 'in', 'to', 'of', 'a', 'that', 'it', 'with']
        english_count = sum(text_lower.count(word) for word in english_words)
        
        # Spanish common words
        spanish_words = ['el', 'la', 'los', 'las', 'y', 'en', 'de', 'que', 'con', 'por']
        spanish_count = sum(text_lower.count(word) for word in spanish_words)
        
        # French common words
        french_words = ['le', 'la', 'les', 'et', 'en', 'de', 'que', 'dans', 'avec', 'pour']
        french_count = sum(text_lower.count(word) for word in french_words)
        
        # German common words
        german_words = ['der', 'die', 'das', 'und', 'in', 'von', 'zu', 'mit', 'für', 'auf']
        german_count = sum(text_lower.count(word) for word in german_words)
        
        counts = {
            'en': english_count,
            'es': spanish_count,
            'fr': french_count,
            'de': german_count
        }
        
        detected = max(counts.items(), key=lambda x: x[1])
        
        if detected[1] > 0:
            return detected[0]
        else:
            return 'en'  # Default to English
    
    def format_text(self, text: str, format_type: str = 'proper') -> str:
        """
        Format text
        
        Args:
            text: Input text
            format_type: 'upper', 'lower', 'title', 'proper', 'sentence'
            
        Returns:
            Formatted text
        """
        if not text:
            return ""
        
        if format_type == 'upper':
            return text.upper()
        elif format_type == 'lower':
            return text.lower()
        elif format_type == 'title':
            return text.title()
        elif format_type == 'sentence':
            # Capitalize first letter of each sentence
            sentences = sent_tokenize(text)
            formatted = []
            for sentence in sentences:
                if sentence:
                    formatted.append(sentence[0].upper() + sentence[1:])
                else:
                    formatted.append(sentence)
            return ' '.join(formatted)
        elif format_type == 'proper':
            # Capitalize first letter of each word
            return text.title()
        else:
            return text

# Global text processor instance
_text_processor = None

def get_text_processor() -> TextProcessor:
    """Get or create text processor instance"""
    global _text_processor
    if _text_processor is None:
        _text_processor = TextProcessor()
    return _text_processor

def clean_text_advanced(text: str, **kwargs) -> str:
    """Advanced text cleaning"""
    processor = get_text_processor()
    return processor.clean_text_advanced(text, **kwargs)

def translate_text(text: str, dest_lang: str = 'en', src_lang: str = 'auto') -> Dict[str, Any]:
    """Translate text"""
    processor = get_text_processor()
    return processor.translate_text(text, dest_lang, src_lang)

def summarize_text(text: str, max_sentences: int = 3, algorithm: str = 'lead') -> str:
    """Summarize text"""
    processor = get_text_processor()
    return processor.summarize_text(text, max_sentences, algorithm)

def text_to_braille(text: str, grade: int = 1) -> str:
    """Convert text to Braille"""
    processor = get_text_processor()
    return processor.text_to_braille(text, grade)

def get_text_statistics(text: str) -> Dict[str, Any]:
    """Get text statistics"""
    processor = get_text_processor()
    return processor.get_text_statistics(text)

def detect_language(text: str) -> str:
    """Detect language"""
    processor = get_text_processor()
    return processor.detect_language(text)

def format_text(text: str, format_type: str = 'proper') -> str:
    """Format text"""
    processor = get_text_processor()
    return processor.format_text(text, format_type)

# Test function
if __name__ == "__main__":
    print("Testing Text Utilities...")
    
    processor = TextProcessor()
    
    # Test text
    test_text = "Hello, this is a test of the text utilities. It includes multiple sentences for testing purposes. Let's see how well it works!"
    
    print(f"Original text: {test_text}")
    print(f"Character count: {len(test_text)}")
    
    # Test cleaning
    cleaned = processor.clean_text_advanced(test_text)
    print(f"\nCleaned text: {cleaned}")
    
    # Test statistics
    stats = processor.get_text_statistics(test_text)
    print(f"\nText Statistics:")
    for key, value in stats.items():
        print(f"  {key}: {value}")
    
    # Test summarization
    summary = processor.summarize_text(test_text, max_sentences=2)
    print(f"\nSummary: {summary}")
    
    # Test Braille conversion
    braille = processor.text_to_braille("Hello World")
    print(f"\nBraille for 'Hello World': {braille}")
    
    # Test language detection
    lang = processor.detect_language(test_text)
    print(f"\nDetected language: {lang}")
    
    print("\nText utilities test complete!")
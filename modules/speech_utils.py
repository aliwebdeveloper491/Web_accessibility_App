

"""
Speech processing utilities for the AI Accessibility Assistant
"""
import speech_recognition as sr
import pyttsx3
from gtts import gTTS
import tempfile
import os
import threading
import queue
import time
from typing import Optional, Dict, Any
import warnings
warnings.filterwarnings('ignore')

class SpeechProcessor:
    """Main speech processing class"""
    
    def __init__(self):
        """Initialize speech recognition and synthesis engines"""
        self.recognizer = sr.Recognizer()
        self.microphone = None
        self.tts_engine = None
        self.is_listening = False
        self.speech_queue = queue.Queue()
        
        # Initialize microphone
        try:
            self.microphone = sr.Microphone()
            self.mic_available = True
        except:
            self.mic_available = False
            print("Warning: Microphone not available")
        
        # Initialize TTS engine
        self.init_tts()
    
    def init_tts(self):
        """Initialize text-to-speech engine"""
        try:
            self.tts_engine = pyttsx3.init()
            self.set_tts_properties()
            self.tts_available = True
        except Exception as e:
            print(f"Warning: pyttsx3 initialization failed: {e}")
            self.tts_available = False
    
    def set_tts_properties(self, rate: int = 150, volume: float = 1.0, 
                          voice_id: Optional[str] = None):
        """Configure TTS properties"""
        if self.tts_engine:
            self.tts_engine.setProperty('rate', rate)
            self.tts_engine.setProperty('volume', volume)
            
            if voice_id:
                self.tts_engine.setProperty('voice', voice_id)
            else:
                voices = self.tts_engine.getProperty('voices')
                if voices:
                    # Try to find a female voice first
                    female_voices = [v for v in voices if 'female' in v.name.lower()]
                    if female_voices:
                        self.tts_engine.setProperty('voice', female_voices[0].id)
                    else:
                        self.tts_engine.setProperty('voice', voices[0].id)
    
    def speech_to_text_live(self, language: str = 'en-US', 
                           timeout: int = 10, phrase_time_limit: int = 30) -> str:
        """
        Convert live speech to text using microphone
        
        Args:
            language: Language code for recognition
            timeout: Timeout in seconds
            phrase_time_limit: Maximum phrase length
            
        Returns:
            Recognized text
        """
        if not self.mic_available:
            return "Microphone not available"
        
        try:
            with self.microphone as source:
                # Adjust for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                
                # Listen for speech
                audio = self.recognizer.listen(
                    source, 
                    timeout=timeout,
                    phrase_time_limit=phrase_time_limit
                )
                
                # Recognize using Google Web Speech API
                text = self.recognizer.recognize_google(audio, language=language)
                return text
                
        except sr.WaitTimeoutError:
            return "No speech detected within timeout period"
        except sr.UnknownValueError:
            return "Could not understand the audio"
        except sr.RequestError as e:
            return f"Speech recognition service error: {e}"
        except Exception as e:
            return f"Error during speech recognition: {str(e)}"
    
    def speech_to_text_file(self, audio_file_path: str, 
                           language: str = 'en-US') -> str:
        """
        Convert speech from audio file to text
        
        Args:
            audio_file_path: Path to audio file
            language: Language code for recognition
            
        Returns:
            Recognized text
        """
        try:
            with sr.AudioFile(audio_file_path) as source:
                audio = self.recognizer.record(source)
                text = self.recognizer.recognize_google(audio, language=language)
                return text
                
        except FileNotFoundError:
            return f"Audio file not found: {audio_file_path}"
        except sr.UnknownValueError:
            return "Could not understand the audio in file"
        except sr.RequestError as e:
            return f"Speech recognition service error: {e}"
        except Exception as e:
            return f"Error processing audio file: {str(e)}"
    
    def text_to_speech_basic(self, text: str, save_to_file: bool = False,
                            filename: Optional[str] = None) -> Optional[str]:
        """
        Convert text to speech using pyttsx3
        
        Args:
            text: Text to convert
            save_to_file: Whether to save to file
            filename: Output filename
            
        Returns:
            Path to saved file or None
        """
        if not self.tts_available or not self.tts_engine:
            return None
        
        try:
            if save_to_file and filename:
                self.tts_engine.save_to_file(text, filename)
                self.tts_engine.runAndWait()
                return filename
            else:
                self.tts_engine.say(text)
                self.tts_engine.runAndWait()
                return None
                
        except Exception as e:
            print(f"TTS Error: {e}")
            return None
    
    def text_to_speech_gtts(self, text: str, language: str = 'en',
                           slow: bool = False, save_to_file: bool = True) -> Optional[str]:
        """
        Convert text to speech using gTTS (Google Text-to-Speech)
        
        Args:
            text: Text to convert
            language: Language code
            slow: Whether to speak slowly
            save_to_file: Whether to save to file
            
        Returns:
            Path to saved file or None
        """
        try:
            tts = gTTS(text=text, lang=language, slow=slow)
            
            if save_to_file:
                # Create temp file
                with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as f:
                    temp_filename = f.name
                
                tts.save(temp_filename)
                return temp_filename
            else:
                # Save to temp file and return path
                with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as f:
                    temp_filename = f.name
                
                tts.save(temp_filename)
                return temp_filename
                
        except Exception as e:
            print(f"gTTS Error: {e}")
            return None
    
    def get_available_voices(self) -> list:
        """Get list of available TTS voices"""
        if self.tts_engine:
            voices = self.tts_engine.getProperty('voices')
            return [
                {
                    'id': voice.id,
                    'name': voice.name,
                    'languages': voice.languages if hasattr(voice, 'languages') else ['en']
                }
                for voice in voices
            ]
        return []
    
    def get_supported_languages(self) -> list:
        """Get list of supported speech recognition languages"""
        return [
            ('English (US)', 'en-US'),
            ('English (UK)', 'en-GB'),
            ('Spanish', 'es-ES'),
            ('French', 'fr-FR'),
            ('German', 'de-DE'),
            ('Hindi', 'hi-IN'),
            ('Chinese', 'zh-CN'),
            ('Arabic', 'ar-SA'),
            ('Russian', 'ru-RU'),
            ('Japanese', 'ja-JP')
        ]

# Global speech processor instance
_speech_processor = None

def get_speech_processor() -> SpeechProcessor:
    """Get or create speech processor instance"""
    global _speech_processor
    if _speech_processor is None:
        _speech_processor = SpeechProcessor()
    return _speech_processor

def speech_to_text_live(language: str = 'en-US') -> str:
    """Live speech to text conversion"""
    processor = get_speech_processor()
    return processor.speech_to_text_live(language)

def speech_to_text_file(audio_file_path: str, language: str = 'en-US') -> str:
    """Audio file to text conversion"""
    processor = get_speech_processor()
    return processor.speech_to_text_file(audio_file_path, language)

def text_to_speech_advanced(text: str, engine: str = 'gtts', 
                           language: str = 'en', **kwargs) -> Optional[str]:
    """
    Advanced text to speech with multiple engine options
    
    Args:
        text: Text to convert
        engine: 'gtts' or 'pyttsx3'
        language: Language code
        **kwargs: Additional arguments
        
    Returns:
        Path to audio file or None
    """
    processor = get_speech_processor()
    
    if engine.lower() == 'gtts':
        return processor.text_to_speech_gtts(text, language, **kwargs)
    elif engine.lower() == 'pyttsx3':
        return processor.text_to_speech_basic(text, **kwargs)
    else:
        raise ValueError(f"Unsupported TTS engine: {engine}")

def get_available_voices() -> list:
    """Get available TTS voices"""
    processor = get_speech_processor()
    return processor.get_available_voices()

def get_supported_languages() -> list:
    """Get supported speech recognition languages"""
    processor = get_speech_processor()
    return processor.get_supported_languages()

def check_microphone_available() -> bool:
    """Check if microphone is available"""
    processor = get_speech_processor()
    return processor.mic_available

def check_tts_available() -> bool:
    """Check if TTS is available"""
    processor = get_speech_processor()
    return processor.tts_available

# Test function
if __name__ == "__main__":
    # Test the module
    print("Testing Speech Utilities...")
    
    processor = SpeechProcessor()
    
    print(f"Microphone available: {processor.mic_available}")
    print(f"TTS available: {processor.tts_available}")
    
    # Test TTS
    test_text = "Hello, this is a test of the speech utilities."
    
    # Using gTTS
    print("Testing gTTS...")
    audio_file = processor.text_to_speech_gtts(test_text, language='en')
    if audio_file:
        print(f"Audio saved to: {audio_file}")
        # Clean up
        os.unlink(audio_file)
    
    # Using pyttsx3
    if processor.tts_available:
        print("Testing pyttsx3...")
        processor.text_to_speech_basic(test_text)
    
    print("Speech utilities test complete!")

import sounddevice as sd
import scipy.io.wavfile as wavfile
import numpy as np
import speech_recognition as sr

def transcribe_audio(filename, language=None):
    """
    Transcribe audio file, optionally specifying the language.
    If no language is provided, defaults to English.
    """
    recognizer = sr.Recognizer()
    
    try:
        with sr.AudioFile(filename) as source:
            audio_data = recognizer.record(source)
        
        print(f"Transcribing audio{' in ' + language if language else ''}...")
        text = recognizer.recognize_google(audio_data, language=language or 'en')
        return text
    except sr.UnknownValueError:
        print("Error: Could not understand the audio.")
        return None
    except sr.RequestError as e:
        print(f"Error: Could not request results from Google Speech Recognition; {e}")
        return None
    except Exception as e:
        print(f"An error occurred during transcription: {e}")
        return None

# def transcribe_with_language_detection(filename):
#     """
#     Transcribe audio with automatic language detection.
#     First transcribes in English, detects language, then re-transcribes in detected language.
#     """
#     # Step 1: Try transcribing in default language (English)
#     initial_text = transcribe_audio(filename, language='bn')
    
#     if not initial_text:
#         print("Initial transcription failed, cannot detect language.")
#         return None
    
#     # Step 2: Detect language of the initial transcription
#     detected_lang = detect_language(initial_text)
    
#     if not detected_lang:
#         print("Language detection failed, returning English transcription.")
#         return initial_text
    
#     # Map detected language to Google Speech Recognition language codes
#     lang_map = {
#         'bn': 'bn-BD',  # Bengali (Bangladesh)
#         'en': 'en-US',  # English (US)
#         'hi': 'hi-IN',  # Hindi (India)
#         'es': 'es-ES',  # Spanish (Spain)
#         'fr': 'fr-FR',  # French (France)
#         # Add more mappings as needed
#     }
    
#     target_lang = lang_map.get(detected_lang, 'en-US')
    
#     # Step 3: If detected language is not English, re-transcribe in that language
#     if detected_lang != 'en':
#         print(f"Re-transcribing in detected language: {target_lang}")
#         final_text = transcribe_audio(filename, language=detected_lang)
#         return final_text if final_text else initial_text
#     else:
#         return initial_text

# DetectorFactory.seed = 0

# def detect_language(text):
#     """
#     Detect the language of the given text.
#     Returns the language code (e.g., 'bn' for Bengali, 'en' for English).
#     """
#     try:
#         if text and len(text.strip()) > 0:
#             lang = detect(text)
#             print(f"Detected language: {lang}")
#             return lang
#         else:
#             print("Error: No valid text for language detection.")
#             return None
#     except Exception as e:
#         print(f"Error in language detection: {e}")
#         return None


import os
from time import sleep
import vlc
from gtts import gTTS
from langdetect import detect, DetectorFactory

# Ensure consistent language detection results
DetectorFactory.seed = 0

def detect_language(text):
    """
    Detect the language of the given text.
    Returns the language code (e.g., 'bn' for Bengali, 'en' for English).
    """
    try:
        if text and len(text.strip()) > 0:
            lang = detect(text)
            print(f"Detected language: {lang}")
            return lang
        else:
            print("Error: No valid text for language detection.")
            return None
    except Exception as e:
        print(f"Error in language detection: {e}")
        return None

def create_tts_object(text, lang='en'):
    """
    Create a gTTS object for the given text and language.
    """
    try:
        tts = gTTS(text=text, lang=lang, slow=False)
        return tts
    except ValueError as e:
        print(f"Error: Unsupported language '{lang}'. Falling back to 'en'.")
        return gTTS(text=text, lang='en', slow=False)
    except Exception as e:
        print(f"Error creating TTS object: {e}")
        return None

def save_audio(tts, filename):
    """
    Save the TTS audio to a file.
    """
    try:
        tts.save(filename)
        print(f"Audio saved as {filename}")
        return True
    except Exception as e:
        print(f"Error saving audio: {e}")
        return False

def text_to_speech_conversion(text, output_file="output.mp3"):
    """
    Convert text to speech with automatic language detection and play the audio.
    """
    print(f"Converting text to speech: {text}")
    detected_lang = detect_language(text)
    
    if not detected_lang:
        print("Language detection failed, using English.")
        detected_lang = 'en'
    
    tts = create_tts_object(text, lang=detected_lang)
    
    if tts:
        save_audio(tts, output_file)
    else:
        print("Failed to create TTS audio.")

def play_audio(filename):
    """
    Play the audio file using VLC.
    """
    try:

        player = vlc.MediaPlayer(filename)
        player.play()
        player.set_rate(1.2)
        print(f"Playing audio file: {filename}")
        media = vlc.Media(filename)
        media.parse()
        duration = media.get_duration() / 1000  # Duration in seconds
        sleep(duration-duration*.1+1)  # Wait for a few seconds to allow audio to play
    except Exception as e:
        print(f"Error playing audio with VLC: {e}")
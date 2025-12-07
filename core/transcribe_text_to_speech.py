from gtts import gTTS
from playsound3 import playsound
import os
from mutagen.mp3 import MP3

def read_question(question_data: dict, language: str):
    """
    Reads a question and its options from a dictionary, converts them to speech,
    and saves it as an audio file.

    Args:
        question_data (dict): A dictionary containing the question and options,
                              structured like the provided JSON object.
        language (str): The language code for the TTS conversion (e.g., 'en' for English).
    
    Returns:
        tuple: A tuple containing the duration of the audio file in seconds
               and the path to the audio file.
    """
    # --- Start of modifications ---

    # 1. Extract the question and options from the input dictionary
    print(question_data)
    question = question_data["questionnaire"]["question"]
    options = question_data["questionnaire"]["options"]
    
    # 2. Construct a single string to be read out.
    # For example: "What is your favorite color? The options are: Red, Blue, Green, Yellow"
    options_text = ", ".join(options)
    full_text_en = f"{question} The options are: {options_text}"
    full_text_bn = f"{question} অপশনগুলো হল: {options_text}"
    
    # --- End of modifications ---
    if language == 'bn':
        full_text = full_text_bn
    else:
        full_text = full_text_en
    print(language)
    tts = gTTS(text=full_text, lang=language)
    audio_file = "question.mp3"
    tts.save(audio_file)
    
    audio = MP3(audio_file)
    duration = audio.info.length
    
    return duration, audio_file

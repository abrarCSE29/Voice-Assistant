from gtts import gTTS
from playsound3 import playsound
import os
from mutagen.mp3 import MP3

def read_question(data: dict):
    """
    Reads a question and its options from a dictionary, converts them to speech,
    and plays the audio.

    Args:
        data (dict): A dictionary containing a 'questionnaire' key, which in turn
                     holds 'question' and 'options' keys.
    
    Returns:
        float: The duration of the audio file in seconds.
    """
    if 'questionnaire' in data:
        questionnaire = data['questionnaire']
        question = questionnaire.get('question')
        options = questionnaire.get('options')

        if question and options:
            text_to_read = f"{question} Your options are: {', '.join(options)}"
            tts = gTTS(text=text_to_read, lang='bn')
            audio_file = "question.mp3"
            tts.save(audio_file)
            
            audio = MP3(audio_file)
            duration = audio.info.length
            
            playsound(audio_file, block=False)
            
            return duration, audio_file

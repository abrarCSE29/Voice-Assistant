import json
from time import sleep
import os

from core.process_question import process_user_answer
from core.transcribe_speech_to_text import record_audio
from core.transcribe_text_to_speech import read_question



def start_assistant():
    with open('core/questions_bangla.json', 'r', encoding="utf-8") as f:
        questions = json.load(f)
        
    for item in questions:
        duration, audio_file = read_question(item)
        sleep(duration)
        os.remove(audio_file)
        user_answer=record_audio()
        
        data = {
            "questionnaire": {
                "question": item.get("questionnaire").get("question"),
                "options": item.get("questionnaire").get("options")
            },
        "answer": user_answer
    }
        selected_option = process_user_answer(data)
        print(selected_option)
        
        
    print(questions)

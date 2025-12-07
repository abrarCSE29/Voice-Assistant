from flask import Blueprint, request, jsonify
from core.transcribe_speech_to_text import transcribe_audio

transcription_bp = Blueprint('transcription', __name__)

@transcription_bp.route('/transcribe', methods=['POST'])
def handle_transcription():
    """
    Receives raw audio data, transcribes it, and returns the text.
    """
     # 1. Check if the 'audio_file' is in the request
    if 'audio_file' not in request.files:
        return jsonify({"error": "No audio file part in the request"}), 400

    audio_file = request.files['audio_file']
    language = request.form.get('language', 'en')

    audio_bytes = audio_file.read()
    
    transcription = transcribe_audio(audio_bytes,language)
    
    if "Error" in transcription:
        print(f"Transcription Error: {transcription}")
        return jsonify({"error": "Failed to transcribe audio"}), 500
    
    return jsonify({"transcription": transcription})

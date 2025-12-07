import time
import os
from flask import Blueprint, jsonify, send_file, request
from core.transcribe_text_to_speech import read_question

question_bp = Blueprint('question', __name__)

@question_bp.route('/generate_audio', methods=['POST'])
def generate_audio():
    """
    Generates audio for a given question text.
    """
    data = request.get_json()
    if not data or 'question' not in data:
        return jsonify({"error": "Missing 'question' in request"}), 400

    question = data.get('question')
    language = data.get('language', 'en')

    try:
        # Generate the audio file for the question
        duration, audio_file = read_question(question,language)
        cache_buster = int(time.time())
        audio_file_url = f"/audio/{os.path.basename(audio_file)}?v={cache_buster}"
        
        # Return the duration and the URL to fetch the audio
        return jsonify({
            "duration": duration,
            "audio_file_url": audio_file_url
        })
    except Exception as e:
        print(f"Error during TTS for question: {e}")
        return jsonify({"error": f"Failed to generate audio for the question: {str(e)}"}), 500

@question_bp.route('/audio/<filename>')
def serve_audio(filename):
    """
    Serves a dynamically generated audio file.
    """
    try:
        # Note: For production, consider a more secure way to handle file serving.
        # This assumes the audio file is in the root directory.
        return send_file(filename, mimetype='audio/mpeg')
    except FileNotFoundError:
        return jsonify({"error": "Audio file not found"}), 404

from flask import Blueprint, request, jsonify
from core.process_question import process_user_answer

answer_bp = Blueprint('answer', __name__)

@answer_bp.route('/process_answer', methods=['POST'])
def process_answer():
    """
    Processes the user's transcribed answer for a specific question.
    """
    data = request.get_json()
    if not data or 'answer' not in data or 'question_data' not in data:
        return jsonify({"error": "Missing 'answer' or 'question_data' in request"}), 400

    user_answer = data.get('answer')
    question_data = data.get('question_data')

    processing_data = {
        "questionnaire": {
            "question": question_data['questionnaire']['question'],
            "options": question_data['questionnaire']['options']
        },
        "answer": user_answer
    }

    try:
        selected_option = process_user_answer(processing_data)
        return jsonify({
            "response": f"The selected option is: {selected_option}"
        })
    except Exception as e:
        print(f"Error processing answer: {e}")
        return jsonify({
            "response": f"No options could be selected."
        })

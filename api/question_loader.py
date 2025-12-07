import json
import os
from flask import Blueprint, jsonify

questions_bp = Blueprint('questions', __name__)

@questions_bp.route('/questions/<filename>', methods=['GET'])
def get_questions(filename):
    """
    Loads a specific questionnaire file from the core directory.
    """
    try:
        filepath = os.path.join('core', filename)
        with open(filepath, 'r', encoding="utf-8") as f:
            questions = json.load(f)
        return jsonify(questions)
    except FileNotFoundError:
        return jsonify({"error": "Questionnaire file not found"}), 404
    except json.JSONDecodeError:
        return jsonify({"error": "Could not decode questionnaire file"}), 500

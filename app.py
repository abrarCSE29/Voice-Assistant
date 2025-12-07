from flask import Flask, render_template
from api.question import question_bp
from api.transcription import transcription_bp
from api.answer import answer_bp
from api.question_loader import questions_bp
import warnings

# Suppress ctranslate2 warning
warnings.filterwarnings("ignore", category=UserWarning, module="ctranslate2")

app = Flask(__name__)

# Register blueprints
app.register_blueprint(question_bp)
app.register_blueprint(transcription_bp)
app.register_blueprint(answer_bp)
app.register_blueprint(questions_bp)

@app.route('/')
def index():
    # Renders the main HTML page
    return render_template('index.html')

if __name__ == '__main__':
    # Make sure to run with debug=False in a production environment
    app.run(host='0.0.0.0', port=5000, debug=False)

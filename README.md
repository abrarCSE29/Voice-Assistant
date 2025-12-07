# Voice Assistant

A sophisticated AI-powered voice assistant that conducts interactive questionnaires through speech recognition and natural language processing. The assistant can read questions aloud, listen to responses, transcribe speech, and intelligently select appropriate answers using advanced language models.

## Features

- **Multilingual Support**: Supports English and Bangla (বাংলা) questionnaires
- **Speech-to-Text**: Advanced transcription using Faster Whisper
- **Text-to-Speech**: Natural voice synthesis with gTTS
- **AI-Powered Processing**: Intelligent answer selection using LangChain and Google Gemini
- **Web Interface**: Modern, responsive web UI with real-time Q&A history
- **REST API**: Complete API for integration with other systems
- **Audio Processing**: Automatic silence detection and audio recording
- **Docker Support**: Containerized deployment with Docker
- **CLI Mode**: Command-line interface for headless operation

## Prerequisites

- Python 3.10 or higher
- Microphone access (for speech input)
- Speakers/headphones (for audio output)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/abrarCSE29/Voice-Assistant.git
cd Voice-Assistant
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
Copy `example.env` to `.env` and configure your API keys:
```bash
cp example.env .env
```

Required environment variables:
- `GOOGLE_API_KEY`: Your Google Gemini API key for AI processing

## Usage

### Web Interface

Start the web application:
```bash
python app.py
```

Open your browser and navigate to `http://localhost:5000`

### Command Line Interface

Run the assistant in CLI mode:
```bash
python main.py
```

### Docker

Build and run with Docker:
```bash
docker build -t voice-assistant .
docker run -p 5000:5000 voice-assistant
```

## Project Structure

```
├── api/                    # Flask API modules
│   ├── answer.py          # Answer processing endpoint
│   ├── question.py        # Question generation endpoint
│   ├── question_loader.py # Questionnaire loading endpoint
│   └── transcription.py   # Speech transcription endpoint
├── core/                  # Core functionality
│   ├── assistant.py       # Main assistant logic
│   ├── audio_input.py     # Audio recording utilities
│   ├── knowledge_base.txt # Knowledge base for AI processing
│   ├── llm.py            # Language model integration
│   ├── process_question.py # Question processing logic
│   ├── questions.json     # English questionnaire
│   ├── questions_bangla.json # Bangla questionnaire
│   ├── speech_to_text.py  # Speech-to-text conversion
│   ├── text_to_speech.py  # Text-to-speech conversion
│   └── transcribe_*.py    # Audio transcription modules
├── templates/             # Web templates
│   └── index.html         # Main web interface
├── app.py                 # Flask web application
├── main.py                # CLI entry point
├── requirements.txt       # Python dependencies
├── pyproject.toml         # Project configuration
├── Dockerfile            # Docker configuration
└── README.md             # This file
```

## API Endpoints

### GET /questions/{filename}
Load questionnaire data from JSON file.

**Parameters:**
- `filename`: Name of the questionnaire file (e.g., `questions.json`, `questions_bangla.json`)

### POST /generate_audio
Generate audio file for a question.

**Request Body:**
```json
{
  "question": {
    "questionnaire": {
      "question": "What is your favorite color?",
      "options": ["Red", "Blue", "Green"]
    }
  },
  "language": "en"
}
```

### POST /transcribe
Transcribe audio file to text.

**Form Data:**
- `audio_file`: Audio file (WebM format)
- `language`: Language code (`en` or `bn`)

### POST /process_answer
Process user answer and select appropriate option.

**Request Body:**
```json
{
  "answer": "I like blue",
  "question_data": {
    "questionnaire": {
      "question": "What is your favorite color?",
      "options": ["Red", "Blue", "Green"]
    }
  }
}
```

## Questionnaire Format

Questionnaires are stored in JSON format with the following structure:

```json
[
  {
    "questionnaire": {
      "question": "What is your favorite color?",
      "options": ["Red", "Blue", "Green", "Yellow"]
    }
  },
  {
    "questionnaire": {
      "question": "How are you feeling today?",
      "options": ["Happy", "Sad", "Excited", "Tired"]
    }
  }
]
```

## Dependencies

Key dependencies include:
- **Flask**: Web framework
- **faster-whisper**: Advanced speech recognition
- **langchain**: LLM framework
- **gTTS**: Google Text-to-Speech
- **PyAudio**: Audio recording
- **python-dotenv**: Environment variable management
- **torch**: Machine learning framework
- **transformers**: Hugging Face transformers

## Development

### Setting up Development Environment

1. Install Python 3.10+
2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install development dependencies:
```bash
pip install -r requirements.txt
```

### Running Tests

```bash
# Add test commands here when tests are implemented
```

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes and commit: `git commit -am 'Add feature'`
4. Push to the branch: `git push origin feature-name`
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support and questions:
- Create an issue on GitHub
- Check the documentation for common solutions

## Acknowledgments

- OpenAI Whisper for speech recognition
- Google Gemini for language processing
- Flask community for the web framework
- All contributors and maintainers

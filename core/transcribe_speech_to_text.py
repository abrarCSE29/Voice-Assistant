import pyaudio
import numpy as np
from faster_whisper import WhisperModel
import warnings
import time

# Suppress ctranslate2 warning
warnings.filterwarnings("ignore", category=UserWarning, module="ctranslate2")

# Audio stream parameters
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 16000
CHUNK = 1024
SILENCE_THRESHOLD = 400
SILENCE_DURATION_TO_STOP = 2.0  # Stop after 2 seconds of silence

# Initialize FastWhisper model
model_size = "models/anuragshas/whisper-small-bn-ct2"
model = WhisperModel(model_size, device="cpu", compute_type="int16")

def is_silent(data, threshold=SILENCE_THRESHOLD):
    """Check if audio chunk is silent based on RMS."""
    if not data:
        return True
    try:
        audio_data = np.frombuffer(data, dtype=np.int16)
        if audio_data.size == 0:
            return True
        rms = np.sqrt(np.mean(np.square(audio_data.astype(np.float32))))
        return rms < threshold and not np.isnan(rms)
    except (ValueError, RuntimeWarning):
        return True

def record_audio():
    """
    Records audio from the microphone, automatically stops on silence,
    and returns the transcribed text.
    """
    p = pyaudio.PyAudio()
    stream = p.open(format=FORMAT,
                    channels=CHANNELS,
                    rate=RATE,
                    input=True,
                    frames_per_buffer=CHUNK)

    print("Listening... Speak into the microphone. Recording will stop after a period of silence.")

    frames = []
    has_spoken = False
    silence_start_time = None

    while True:
        try:
            data = stream.read(CHUNK, exception_on_overflow=False)
            
            if not is_silent(data):
                if not has_spoken:
                    print("Speech detected, recording...")
                has_spoken = True
                silence_start_time = None
                frames.append(data)
            elif has_spoken:
                frames.append(data) # Record the silence after speech
                if silence_start_time is None:
                    silence_start_time = time.time()
                
                if time.time() - silence_start_time > SILENCE_DURATION_TO_STOP:
                    print("Silence detected, stopping recording.")
                    break
        except KeyboardInterrupt:
            print("Recording stopped by user.")
            break
    
    print("Finished recording.")
    
    # Stop and close the stream
    stream.stop_stream()
    stream.close()
    p.terminate()

    if not frames:
        return ""

    audio_data = b''.join(frames)
    audio_np = np.frombuffer(audio_data, dtype=np.int16).astype(np.float32) / 32768.0

    if audio_np.size == 0:
        return ""

    print("Transcribing audio...")
    segments, _ = model.transcribe(audio_np, beam_size=5, language="bn")
    
    transcribed_text = " ".join(segment.text for segment in segments)
    
    print(f"Transcription: {transcribed_text}")
    with open("answer.txt","w",encoding="utf-8") as f:
        f.write(transcribed_text.strip())
    return transcribed_text.strip()

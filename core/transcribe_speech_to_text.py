import numpy as np
from faster_whisper import WhisperModel
import warnings
import soundfile as sf
from scipy.signal import resample
from pydub import AudioSegment
import os

# Suppress ctranslate2 warning
warnings.filterwarnings("ignore", category=UserWarning, module="ctranslate2")

# Expected audio parameters for Whisper model
EXPECTED_FORMAT = np.int16  # Equivalent to pyaudio.paInt16
EXPECTED_CHANNELS = 1       # Mono
EXPECTED_RATE = 16000      # 16kHz

# Initialize FastWhisper model
model_size = "models/anuragshas/whisper-small-bn-ct2"
model = WhisperModel(model_size, device="cpu", compute_type="float32")

def reformat_audio_buffer(audio_data, input_sample_rate, input_channels):
    """
    Reformats audio data to match expected parameters (format, channels, sample rate).
    
    Parameters:
    - audio_data: Numpy array of audio samples
    - input_sample_rate: Sample rate of input audio (e.g., 44100, 16000)
    - input_channels: Number of channels in input audio (1 for mono, 2 for stereo)
    
    Returns:
    - Reformatted numpy array matching EXPECTED_FORMAT, EXPECTED_CHANNELS, EXPECTED_RATE
    """
    try:
        # Ensure audio is float32 for processing
        if audio_data.dtype == np.int16:
            audio_np = audio_data.astype(np.float32) / 32768.0
        elif audio_data.dtype == np.float32:
            audio_np = audio_data
        elif audio_data.dtype == np.int8:
            audio_np = audio_data.astype(np.float32) / 128.0
        elif audio_data.dtype == np.int32:
            audio_np = audio_data.astype(np.float32) / 2147483648.0
        else:
            audio_np = np.float32(audio_data)
            print(f"Converted audio data to float32 from {audio_data.dtype}")
        if audio_np.size == 0:
            raise ValueError("No audio data provided")

        # Convert to mono if multi-channel
        if input_channels > 1:
            audio_np = np.mean(audio_np, axis=1)

        # Resample if input sample rate differs from expected
        if input_sample_rate != EXPECTED_RATE:
            num_samples = int(len(audio_np) * EXPECTED_RATE / input_sample_rate)
            audio_np = resample(audio_np, num_samples)

        return audio_np
    except Exception as e:
        raise ValueError(f"Error reformatting audio buffer: {e}")

def transcribe_audio(audio_bytes,language):
    """
    Transcribes audio from raw bytes, saves it as a temporary WAV file, 
    and processes it using the Whisper model.
    
    Parameters:
    - audio_bytes: Raw bytes representing the audio data in WAV format
    
    Returns:
    - Transcribed text or error message
    """
    try:
        # Save the received audio bytes to a file in the working directory
        temp_file_path = "audio.webm"
        with open(temp_file_path, "wb") as temp_file:
            temp_file.write(audio_bytes)

        print(f"Saved audio file: {temp_file_path}")
        audio = AudioSegment.from_file(temp_file_path, format='webm')
        wav_path = 'temp.wav'
        audio.export(wav_path, format='wav')

        # Read the audio data from the temporary file
        try:
            audio_data, sample_rate = sf.read(wav_path)
            channels = audio_data.shape[1] if len(audio_data.shape) > 1 else 1
        finally:
            # Ensure the temporary file is deleted even if reading fails
            os.remove(temp_file_path)
            os.remove(wav_path)
            print(f"Deleted temporary WAV file: {temp_file_path}")

        # Reformat audio to match the expected parameters for the Whisper model
        audio_np = reformat_audio_buffer(audio_data, sample_rate, channels)

        print("Transcribing audio...")
        # Transcribe using the Whisper model
        print(language)
        segments, _ = model.transcribe(audio_np, beam_size=5, language=language)
        
        # Join the transcribed segments into a single string
        transcribed_text = " ".join(segment.text for segment in segments)
        
        print(f"Transcription: {transcribed_text}")
        return transcribed_text.strip()

    except Exception as e:
        print(f"Error during transcription: {e}")
        # Return a more informative error message
        return f"Error during transcription: {e}"

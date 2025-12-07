import sounddevice as sd
import scipy.io.wavfile as wavfile
import numpy as np
import time

def record_audio(filename, sample_rate=44100, silence_threshold=100, silence_duration=5):
    """
    Record audio until 5 seconds of inactivity (silence) is detected.
    
    Parameters:
    - filename: Output WAV file name
    - sample_rate: Audio sampling rate (Hz)
    - silence_threshold: Amplitude below which audio is considered silent
    - silence_duration: Seconds of silence before stopping (default 5)
    """
    print("Recording... Speak or make noise. Recording stops after 5 seconds of silence.")
    
    # Initialize variables
    chunk_duration = 1.0  # Process audio in 1-second chunks
    chunk_samples = int(sample_rate * chunk_duration)
    silence_seconds = 0  # Counter for consecutive silent seconds
    audio_data = []  # Store all recorded audio chunks
    recording = True
    
    def callback(indata, frames, time_info, status):
        """Callback function to process audio chunks in real-time."""
        nonlocal silence_seconds, recording, audio_data
        if status:
            print(f"Error in recording: {status}")
            return
        
        # Calculate max amplitude of the current chunk
        max_amplitude = np.max(np.abs(indata))
        
        # Append chunk to audio data
        audio_data.append(indata.copy())
        
        # Check if chunk is silent
        print(f"Max amplitude: {max_amplitude:.2f}")
        if max_amplitude < silence_threshold:
            silence_seconds += chunk_duration
            print(f"Silence detected ({silence_seconds:.1f}s of silence)...")
        else:
            silence_seconds = 0  # Reset silence counter if sound is detected
            print("Sound detected, continuing recording...")
        
        # Stop recording if silence persists for 5 seconds
        if silence_seconds >= silence_duration:
            recording = False
    
    try:
        # Start stream for recording
        with sd.InputStream(samplerate=sample_rate, channels=1, dtype='int16', 
                          blocksize=chunk_samples, callback=callback):
            while recording:
                time.sleep(0.1)  # Keep stream alive without busy-waiting
        
        print("Recording finished.")
        
        # Combine all chunks into a single array
        if audio_data:
            audio = np.concatenate(audio_data, axis=0)
            
            # Save the recorded audio as a WAV file
            wavfile.write(filename, sample_rate, audio)
            print(f"Audio saved as {filename}")
        else:
            print("No audio recorded.")
            
    except Exception as e:
        print(f"An error occurred: {e}")
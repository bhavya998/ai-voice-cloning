"""
Trim audio file to first 25 seconds for voice cloning reference
"""
from pydub import AudioSegment
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_FILE = os.path.join(BASE_DIR, "Is_AI_Killing_Your_Brain_128k.mp3")
OUTPUT_FILE = os.path.join(BASE_DIR, "reference_voice.wav")
TRIM_MS = 25000

def main():
    print(f"Loading audio from: {INPUT_FILE}")

    if not os.path.exists(INPUT_FILE):
        raise FileNotFoundError(f"Input file not found: {INPUT_FILE}")

    # Load the audio file (supports mp3, wav, and more by extension)
    audio = AudioSegment.from_file(INPUT_FILE)

    duration_seconds = len(audio) / 1000
    print(f"Original duration: {duration_seconds:.2f} seconds")

    trim_duration = min(TRIM_MS, len(audio))
    audio_trimmed = audio[:trim_duration]
    print(f"Trimmed to: {trim_duration/1000:.2f} seconds")

    audio_trimmed.export(OUTPUT_FILE, format="wav")
    print(f"Saved reference audio to: {OUTPUT_FILE}")
    print(f"\nFile size: {os.path.getsize(OUTPUT_FILE) / 1024 / 1024:.2f} MB")

if __name__ == "__main__":
    main()

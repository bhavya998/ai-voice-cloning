"""
Transcribe the reference audio using speech recognition
This will generate the reference text needed for voice cloning
"""
import speech_recognition as sr
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
REFERENCE_AUDIO = os.path.join(BASE_DIR, "reference_voice.wav")
OUTPUT_FILE = os.path.join(BASE_DIR, "reference_transcript.txt")

def main():
    print("Transcribing reference audio...")
    print(f"Audio file: {REFERENCE_AUDIO}")

    if not os.path.exists(REFERENCE_AUDIO):
        print(f"ERROR: Audio file not found: {REFERENCE_AUDIO}")
        return

    recognizer = sr.Recognizer()

    with sr.AudioFile(REFERENCE_AUDIO) as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio_data = recognizer.record(source)
        print("\nRecognizing speech...")

    try:
        text = recognizer.recognize_google(audio_data)
        print(f"\n{'=' * 60}")
        print("TRANSCRIPTION:")
        print(f"{'=' * 60}")
        print(text)
        print(f"{'=' * 60}")

        with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
            f.write(text)

        print(f"\nTranscript saved to: {OUTPUT_FILE}")
        print(f"Character count: {len(text)}")
    except sr.UnknownValueError:
        print("ERROR: Could not understand audio")
    except sr.RequestError as e:
        print(f"ERROR: Could not request results; {e}")

    print("\nNext step: use this transcript as reference text if you switch off x_vector_only_mode.")

if __name__ == "__main__":
    main()

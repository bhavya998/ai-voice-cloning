"""
Voice Cloning Script - OPTIMIZED VERSION
Using x_vector_only_mode with natural speech parameters
"""
import torch
import soundfile as sf
from qwen_tts import Qwen3TTSModel
import os
from datetime import datetime
import gc
import time

# Clear GPU memory before starting
gc.collect()
if torch.cuda.is_available():
    torch.cuda.empty_cache()
    print("GPU memory cleared")

# Configuration
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
REFERENCE_AUDIO = os.path.join(BASE_DIR, "reference_voice.wav")
SCRIPT_FILE = os.path.join(BASE_DIR, "sample_script.txt")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ============================================================
# WORKING PARAMETERS (V1) - Stable but slightly robotic
# Uncomment these and comment V2 to roll back
# ============================================================
STABLE_GEN_KWARGS = dict(
    max_new_tokens=2048,
    do_sample=True,
    top_k=30,                    # Lower top_k for focused sampling
    top_p=0.9,                   # Nucleus sampling
    temperature=0.6,             # Lower temp for stability
    repetition_penalty=1.1,      # Prevent repetition
)

# ============================================================
# NATURAL PARAMETERS (V2) - More human-like speech
# Higher temp for expressiveness, tuned sampling for variety
# ============================================================
# NATURAL_GEN_KWARGS = dict(
#     max_new_tokens=2048,
#     do_sample=True,
#     top_k=40,                    # Slightly higher for more variety
#     top_p=0.92,                  # Slightly higher nucleus sampling
#     temperature=0.75,            # Higher temp = more natural variation
#     repetition_penalty=1.08,     # Slightly lower to allow natural repeats
#     # Subtalker params for prosody generation
#     subtalker_dosample=True,
#     subtalker_top_k=40,
#     subtalker_top_p=0.92,
#     subtalker_temperature=0.75,
# )

# Active parameters (switch between V1 and V2)
ACTIVE_KWARGS = STABLE_GEN_KWARGS
PROFILE_NAME = "stable_v1"

def load_model():
    """Load the Qwen3-TTS Base model"""
    print("=" * 60)
    print("Loading Qwen3-TTS-12Hz-1.7B-Base model...")
    if torch.cuda.is_available():
        print("Device: cuda:0")
        device_map = "cuda:0"
        dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
        print(f"Dtype: {dtype}")
    else:
        print("Device: cpu")
        device_map = "cpu"
        dtype = torch.float32
        print("Dtype: torch.float32")
    print("=" * 60)
    
    model = Qwen3TTSModel.from_pretrained(
        "Qwen/Qwen3-TTS-12Hz-1.7B-Base",
        device_map=device_map,
        dtype=dtype,
    )
    
    print("Model loaded!")
    return model

def main():
    print("=" * 60)
    print(f"Voice Cloning - {PROFILE_NAME.upper()}")
    print(f"Temperature: {ACTIVE_KWARGS['temperature']}, top_k: {ACTIVE_KWARGS['top_k']}")
    print("=" * 60)
    
    # Check reference audio
    if not os.path.exists(REFERENCE_AUDIO):
        print(f"ERROR: No reference audio at: {REFERENCE_AUDIO}")
        return
    
    # Load model
    model = load_model()
    
    # Read script
    if os.path.exists(SCRIPT_FILE):
        with open(SCRIPT_FILE, 'r', encoding='utf-8') as f:
            script_text = f.read().strip()
        if not script_text:
            print("WARNING: sample_script.txt is empty. Using fallback text.")
            script_text = "Hello everyone, welcome to this video about AI."
    else:
        script_text = "Hello everyone, welcome to this video about AI."
    
    print(f"\nScript: {script_text[:80]}...")
    print(f"Length: {len(script_text)} chars")
    
    # Generate speech with the active parameter profile
    print("\n" + "=" * 60)
    print(f"Generating with {PROFILE_NAME.upper()} parameters...")
    print("=" * 60)

    start = time.time()
    
    wavs, sr = model.generate_voice_clone(
        text=script_text,
        language="English",
        ref_audio=REFERENCE_AUDIO,
        ref_text="",  # Not needed with x_vector_only_mode
        x_vector_only_mode=True,  # Speaker embedding only
        **ACTIVE_KWARGS,
    )
    
    gen_time = time.time() - start
    
    # Save output
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = os.path.join(OUTPUT_DIR, f"{PROFILE_NAME}_{timestamp}.wav")
    
    sf.write(output_file, wavs[0], sr)
    
    print(f"\n{'=' * 60}")
    print(f"SUCCESS!")
    print(f"File: {output_file}")
    print(f"Time: {gen_time:.1f}s")
    print(f"Duration: {len(wavs[0]) / sr:.1f}s")
    print(f"{'=' * 60}")

if __name__ == "__main__":
    main()

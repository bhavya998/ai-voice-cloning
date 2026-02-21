# 🎙️ Qwen3-TTS Voice Cloning

This repository contains an optimized, high-fidelity voice cloning Python script leveraging the **Qwen3-TTS-12Hz-1.7B-Base** model. It uses `x_vector_only_mode` for powerful zero-shot speaker adaptation, meaning it can clone a voice purely from its acoustic signature (timbre, pitch, accent) without requiring a transcript of the reference audio.

## 🚀 Features

- **Zero-Shot Voice Cloning:** Clone any voice using just a 15-60 second audio sample. No reference transcript required.
- **Natural Speech Parameters:** Carefully tuned generation parameters (Top-K, Top-P, Temperature) to produce highly expressive, human-like speech while avoiding robotic monotones.
- **Optimized VRAM Management:** Clears GPU memory efficiently to prevent Out Of Memory (OOM) crashes on consumer GPUs.
- **Dual Profiles:** Built-in parameter profiles for 'Stable/Professional' and 'Natural/Expressive' speech styles.

## 🛠️ Setup & Installation

### Prerequisites

- Python 3.8+
- An NVIDIA GPU (Highly recommended for fast inference)

### 1. Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

*(Note: Depending on your system, you may also need to install PyTorch manually with CUDA support, via `pip install torch --index-url https://download.pytorch.org/whl/cu118` or similar).*

## 📖 How to Use

### 1. Prepare Your Reference Audio

Record **15 to 60 seconds** of clean, high-quality audio speaking naturally.

- **Format:** MP3 or WAV (e.g., `reference_voice.wav`).
- **Style:** Speak with the exact tone, energy, and emotion you want the AI to inherit.

Place your audio file into the project directory and update `voice_clone.py`:

```python
REFERENCE_AUDIO = os.path.join(BASE_DIR, "reference_voice.wav")
```

### 2. Prepare Your Script

Create a text file named `sample_script.txt` in the project directory and paste the text you want the AI to read. (If the script isn't found, it falls back to a default hardcoded string in the code).

### 3. Run the Cloner

Simply execute the main script:

```bash
python voice_clone.py
```

Check the generated files inside the `/outputs` folder! Timestamped WAV files will be generated securely.

## 🎛️ Tuning Generation Parameters

Inside `voice_clone.py`, you can easily toggle between predefined profiles or build your own.

- **`STABLE_GEN_KWARGS`:** Lower temperature and focused sampling (`top_k=30`, `temperature=0.6`). Best for professional narrations, audiobooks, and documentaries where absolute stability is required.
- **`NATURAL_GEN_KWARGS`:** Higher variation (`top_k=40`, `temperature=0.75`). Best for YouTube videos, podcasts, and casual dialogue to introduce emotional nuance and human-like imperfections.

## ⚠️ Notes

- Depending on the length of your reference audio and the text you are generating, generation times will vary based on your GPU VRAM format mapping.
- The `x_vector_only_mode=True` parameter is what enables transcription-free generation. Do not disable it unless providing a perfectly matched `ref_text`.

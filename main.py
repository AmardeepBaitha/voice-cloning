# Cell 1: Verify GPU and install maintained Coqui TTS fork + audio tools
import os
import torch

print(f"PyTorch: {torch.__version__} | CUDA available: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"GPU: {torch.cuda.get_device_name(0)}")
else:
    print("WARNING: No GPU detected. Switch to Runtime -> Change runtime type -> T4 GPU.")

#!pip install -q coqui-tts torchcodec soundfile librosa matplotlib
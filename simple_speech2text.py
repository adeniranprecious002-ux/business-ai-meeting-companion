import warnings
import torch
from transformers import pipeline
from transformers.utils import logging as hf_logging

hf_logging.set_verbosity_error()
warnings.filterwarnings("ignore")

pipe = pipeline(
    "automatic-speech-recognition",
    model="openai/whisper-tiny.en",
    chunk_length_s=30,
)

audio_file = 'downloaded_audio.mp3'
result = pipe(audio_file, batch_size=8)["text"]
print(result)
# Business AI Meeting Companion

An AI-powered app that turns a recorded meeting into a concise list of key points. Upload an audio file, and the app transcribes it with **OpenAI Whisper**, then summarizes it with a **Llama model on IBM watsonx**, all through a simple **Gradio** web interface.

## Features

- Speech-to-text transcription of uploaded audio (MP3 recommended) using `openai/whisper-tiny.en`
- Summarization and key-point extraction with a watsonx-hosted Llama model
- LLM post-processing that often smooths over small transcription errors
- Simple browser UI: upload, submit, read the result

## Screenshot

![Business AI Meeting Companion app showing an uploaded audio file and the generated key points](screenshots/app.png)

## How It Works

```
Audio file ──► Whisper (speech-to-text) ──► Prompt template ──► watsonx Llama ──► Key points
                                                                     │
                                                      Gradio web interface (upload / output)
```

1. **Whisper** (via Hugging Face `transformers` pipeline) transcribes the audio in 30-second chunks.
2. A **LangChain `PromptTemplate`** wraps the transcript: *"List the key points with details from the following context: {context}"*.
3. The prompt is chained to the **WatsonxLLM** model (`pt | llm_model`) and the response is returned.
4. **Gradio** displays the result in a textbox.

## Tech Stack

| Component | Purpose |
|-----------|---------|
| OpenAI Whisper (`whisper-tiny.en`) | Speech-to-text |
| IBM watsonx + Llama (`meta-llama/llama-4-maverick-17b-128e-instruct-fp8`) | Summarization / key points |
| LangChain (`langchain_core`, `langchain_ibm`) | Prompt template and LLM chaining |
| Hugging Face Transformers + PyTorch (CPU) | Running Whisper |
| Gradio | Web UI |
| ffmpeg | Audio decoding |

## Project Structure

```
.
├── simple_speech2text.py   # Step 1: download sample audio and transcribe it
├── hello.py                # Gradio warm-up demo
├── speech2text_app.py      # Step 2: Gradio transcription app
├── simple_llm.py           # Step 3: test the watsonx LLM on its own
├── speech_analyzer.py      # Step 4: full app (transcribe + summarize)
├── screenshots/
│   └── app.png             # Screenshot of the running app
└── README.md
```

## Prerequisites

- Python 3 with `pip`
- `ffmpeg`
- Access to IBM watsonx. In the Skills Network lab environment, credentials are pre-configured (`project_id="skills-network"`). To run elsewhere, you need your own IBM watsonx API key and project ID.

## Setup

```bash
# Create and activate a virtual environment
pip3 install virtualenv
virtualenv my_env
source my_env/bin/activate

# Install dependencies (CPU build of PyTorch)
pip install torch==2.7.1 --index-url https://download.pytorch.org/whl/cpu
pip install transformers==5.15.0 huggingface-hub==1.27.0 gradio==5.36.2 <remaining packages from the lab instructions>

# Install ffmpeg
sudo apt update
sudo apt install ffmpeg -y
```

## Usage

Run the full app:

```bash
python3 speech_analyzer.py
```

Then open the app in your browser (served on `http://0.0.0.0:7860`), upload an audio file, and click **Submit**. The output box shows the key points from your recording.

Other scripts:

```bash
python3 simple_speech2text.py   # transcribe the sample audio in the terminal
python3 speech2text_app.py      # transcription-only web app
python3 simple_llm.py           # sanity-check the LLM connection
```

Press `Ctrl+C` in the terminal to stop a running app.

## Configuration

Model behavior is set in `speech_analyzer.py`:

| Parameter | Value | Meaning |
|-----------|-------|---------|
| `MAX_NEW_TOKENS` | 700 | Maximum tokens the LLM can generate |
| `TEMPERATURE` | 0.1 | Lower values give more focused, predictable output |
| `chunk_length_s` | 30 | Whisper audio chunk length in seconds |
| `batch_size` | 8 | Number of chunks processed at once |

To switch models, change the `model_id` in `WatsonxLLM(...)`, or replace it with a Hugging Face Hub or OpenAI model.

## Troubleshooting

- **`ffmpeg` not found:** re-run the `apt install ffmpeg` commands.
- **Port 7860 already in use:** stop the previously running app with `Ctrl+C`.
- **Import errors:** make sure `(my_env)` appears in your terminal prompt; if not, run `source my_env/bin/activate`.
- **LLM authentication errors:** check your watsonx credentials and project ID.

## Credits

Based on the Skills Network guided project *Business AI Meeting Companion STT* by Sina Nazeri (IBM). Lab content is licensed under Apache 2.0. Whisper's code and model weights are released under the MIT License.
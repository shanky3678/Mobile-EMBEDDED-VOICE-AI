# 🎤 LFM2.5-Audio Mobile Runner

Run Liquid AI's LFM-2.5-Audio model (1.5B parameters) on your Android mobile device using Termux. This project provides a complete solution with automatic model downloading, local inference, and a web-based UI with optional external access via Cloudflare tunnel.

## 📱 Overview

This script allows you to run the LFM-2.5-Audio model directly on your Moto G5 Plus (or similar Android device) with:
- Automatic model download from HuggingFace
- Web-based UI for easy interaction
- Speech-to-text transcription
- Text generation capabilities
- Optional Cloudflare tunnel for remote access
- Completely local processing (no cloud required)

## ⚙️ Requirements

### Hardware
- Android device (Moto G5 Plus or similar)
- At least 3GB free storage
- 2GB+ RAM recommended

### Software
- Termux app installed
- Python 3.8 or higher
- Internet connection (for initial setup and model download)

## 🚀 Installation Guide

### Step 1: Install Termux

1. Download Termux from F-Droid (recommended) or GitHub:
   - F-Droid: https://f-droid.org/packages/com.termux/
   - GitHub: https://github.com/termux/termux-app/releases

2. Open Termux and update packages:
```bash
pkg update && pkg upgrade
```

### Step 2: Install Required Packages

Install Python and essential build tools:
```bash
pkg install python python-pip git cmake clang build-essential
```

Install additional dependencies:
```bash
pkg install rust binutils libffi openssl
```

### Step 3: Clone or Download This Project

Option A: If you have git:
```bash
cd ~
git clone <your-repo-url>
cd Mobile-embedded-Voice-AI
```

Option B: Manual download:
```bash
cd ~
mkdir -p Mobile-embedded-Voice-AI
cd Mobile-embedded-Voice-AI
# Copy the files (lfm_audio_app.py and requirements.txt) to this directory
```

### Step 4: Set Up Python Environment

Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate
```

Upgrade pip:
```bash
pip install --upgrade pip
```

### Step 5: Install Python Dependencies

Install the required Python packages:
```bash
pip install -r requirements.txt
```

**Note**: Installing `llama-cpp-python` may take 10-20 minutes as it compiles from source. Be patient!

If you encounter issues with llama-cpp-python, try:
```bash
CMAKE_ARGS="-DLLAMA_BLAS=ON -DLLAMA_BLAS_VENDOR=OpenBLAS" pip install llama-cpp-python --no-cache-dir
```

### Step 6: (Optional) Install Cloudflared

For external access via Cloudflare tunnel:
```bash
pkg install cloudflared
```

Or download manually from:
https://github.com/cloudflare/cloudflared/releases

## 📖 Usage

### Basic Usage (Local Only)

Run the script to download the model and start the web UI:
```bash
python lfm_audio_app.py
```

On first run, this will:
1. Download the LFM-2.5-Audio model (~1.5GB, be patient)
2. Load the model into memory
3. Start a web server on port 7860

Access the UI at: **http://localhost:7860**

### Usage with Cloudflare Tunnel (External Access)

To enable external access from anywhere:
```bash
python lfm_audio_app.py --tunnel
```

This will display a public URL like:
```
✓ Public URL: https://xxxxx.trycloudflare.com
```

Share this URL to access your model from any device with internet connection.

### Command-Line Options

```bash
# Download model only, don't start UI
python lfm_audio_app.py --download-only

# Force re-download the model
python lfm_audio_app.py --force-download

# Enable Cloudflare tunnel for external access
python lfm_audio_app.py --tunnel

# Test mode: load model but don't start UI
python lfm_audio_app.py --no-ui

# Combine options
python lfm_audio_app.py --tunnel --force-download
```

## 🖥️ Web Interface

The web UI has three tabs:

### 1. Audio Transcription
- Record audio using your microphone
- Upload audio files
- Get text transcriptions

### 2. Text Generation
- Enter text prompts
- Generate text responses
- Chat with the model

### 3. About
- View system information
- Model details
- Usage tips

## 💾 Storage Locations

The model is downloaded to:
```
~/.cache/lfm_audio/lfm-2.5-audio-1.5b-q4_0.gguf
```

Size: ~1.5GB (quantized version)

## 🔧 Troubleshooting

### Issue: "llama-cpp-python not installed"

**Solution**: Reinstall llama-cpp-python:
```bash
pip uninstall llama-cpp-python
pip install llama-cpp-python --no-cache-dir
```

### Issue: "Out of memory" or slow performance

**Solution**: Reduce context window in `lfm_audio_app.py`:
```python
llm = Llama(
    model_path=model_path,
    n_ctx=1024,  # Reduce from 2048
    n_threads=2,  # Reduce from 4
    ...
)
```

### Issue: Download fails or is very slow

**Solution**:
1. Ensure stable internet connection
2. Try downloading at a different time
3. Use `--force-download` to retry

### Issue: Port 7860 already in use

**Solution**: Kill existing processes:
```bash
pkill -f "gradio"
pkill -f "lfm_audio_app"
```

Or modify the port in the script (change `server_port=7860`).

### Issue: Cloudflare tunnel not working

**Solution**:
1. Check cloudflared installation: `cloudflared --version`
2. Reinstall: `pkg install cloudflared`
3. Check firewall/network settings

## ⚡ Performance Tips

1. **Close other apps**: Free up RAM before running
2. **Keep phone plugged in**: Model inference is CPU-intensive
3. **Use WiFi**: For downloading the model
4. **Reduce context window**: If experiencing slowness
5. **Cool down**: Take breaks to prevent overheating

## 🔒 Security Notes

- The web UI runs on `0.0.0.0` (all interfaces) to allow network access
- Use Cloudflare tunnel cautiously - anyone with the URL can access your model
- Tunnel URLs are temporary and change on restart
- Never share sensitive data through public tunnels
- The model runs entirely locally - no data is sent to external servers

## 📊 Expected Performance

On Moto G5 Plus:
- Model loading: 30-60 seconds
- Text generation: 2-5 seconds per response
- Audio transcription: 5-10 seconds per 10-second clip
- Memory usage: ~1.5-2GB

## 🛠️ Advanced Configuration

### Adjusting Model Parameters

Edit `lfm_audio_app.py` to modify:
```python
llm = Llama(
    model_path=model_path,
    n_ctx=2048,        # Context window size
    n_threads=4,       # CPU threads (adjust based on cores)
    n_gpu_layers=0,    # GPU layers (0 for CPU-only)
    verbose=False      # Set True for debugging
)
```

### Changing Response Parameters

In the `process_text()` function:
```python
response = llm(
    text_input,
    max_tokens=512,    # Maximum response length
    temperature=0.7,   # Creativity (0.0-1.0)
    top_p=0.9,        # Diversity
    echo=False
)
```

## 📝 Project Structure

```
Mobile-embedded-Voice-AI/
├── lfm_audio_app.py    # Main application script
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## 🤝 Contributing

Feel free to submit issues or pull requests for improvements!

## 📄 License

This project is for educational and experimental purposes. The LFM-2.5-Audio model is provided by Liquid AI - check their licensing terms.

## 🔗 Resources

- Liquid AI: https://www.liquid.ai/
- LFM-2.5-Audio Model: https://huggingface.co/LiquidAI/LFM-2.5-Audio-1.5B-GGUF
- Termux: https://termux.dev/
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Gradio: https://gradio.app/

## ⚠️ Known Limitations

1. **Audio Processing**: The current version has basic audio support. Full audio-to-audio processing may require additional integration with the model's specific audio handling.

2. **Model Capabilities**: This is an experimental setup. Some features of the original model may not be fully accessible through this interface.

3. **Performance**: Mobile devices have limited resources. Processing times will be slower than desktop/server deployments.

## 🎯 Next Steps

After successful setup:
1. Test with short text prompts first
2. Experiment with audio transcription
3. Monitor performance and adjust parameters
4. Explore different use cases

## 💡 Tips

- Start with `--download-only` to download the model first
- Use `--no-ui` to test model loading without launching UI
- Keep Termux app in foreground for best performance
- Use a phone cooler or cooling breaks for extended sessions

---

**Enjoy running AI models on your mobile device!** 🚀📱

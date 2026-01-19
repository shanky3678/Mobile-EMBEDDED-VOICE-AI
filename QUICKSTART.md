# ⚡ Quick Start Guide

## First Time Setup (5 commands)

```bash
# 1. Navigate to the project directory
cd ~/Mobile-embedded-Voice-AI

# 2. Run the setup script (takes 20-30 min)
bash setup_termux.sh

# 3. Activate virtual environment
source venv/bin/activate

# 4. Download the model (takes 5-10 min, ~1.5GB)
python lfm_audio_app.py --download-only

# 5. Start the app
python lfm_audio_app.py
```

Access at: **http://localhost:7860**

## Subsequent Runs (3 commands)

```bash
# 1. Navigate to project
cd ~/Mobile-embedded-Voice-AI

# 2. Activate virtual environment
source venv/bin/activate

# 3. Start the app
python lfm_audio_app.py
```

## With External Access (Cloudflare Tunnel)

```bash
# Start with tunnel enabled
python lfm_audio_app.py --tunnel

# You'll get a public URL like:
# https://xxxxx.trycloudflare.com
```

## Common Commands

```bash
# Just download model, don't start UI
python lfm_audio_app.py --download-only

# Force re-download model
python lfm_audio_app.py --force-download

# Test model loading only
python lfm_audio_app.py --no-ui

# Stop the server
# Press Ctrl+C in the terminal

# Deactivate virtual environment
deactivate
```

## Troubleshooting Quick Fixes

```bash
# Kill stuck processes
pkill -f "gradio"
pkill -f "lfm_audio_app"

# Reinstall llama-cpp-python if issues
pip uninstall llama-cpp-python
pip install llama-cpp-python --no-cache-dir

# Check if model downloaded
ls -lh ~/.cache/lfm_audio/

# Update dependencies
pip install -r requirements.txt --upgrade
```

## File Locations

- **Model**: `~/.cache/lfm_audio/lfm-2.5-audio-1.5b-q4_0.gguf`
- **Size**: ~1.5GB
- **Virtual env**: `~/Mobile-embedded-Voice-AI/venv/`

## Performance Tips

1. Close other apps before running
2. Keep phone plugged in
3. Use WiFi for downloading
4. Keep Termux in foreground

## Need Help?

Check the full README.md for detailed instructions and troubleshooting.

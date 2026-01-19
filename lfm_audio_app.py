#!/usr/bin/env python3
"""
LFM2.5-Audio Mobile Runner
A script to run Liquid AI's LFM2.5-Audio model on mobile devices with web UI
"""

import os
import sys
import argparse
from pathlib import Path
from huggingface_hub import hf_hub_download
import gradio as gr
import subprocess
import signal
import atexit

# Global variables
MODEL_REPO = "LiquidAI/LFM-2.5-Audio-1.5B-GGUF"
MODEL_FILE = "lfm-2.5-audio-1.5b-q4_0.gguf"
MODEL_DIR = Path.home() / ".cache" / "lfm_audio"
cloudflared_process = None


def download_model(force=False):
    """Download the LFM2.5-Audio model from HuggingFace"""
    print("=" * 60)
    print("MODEL DOWNLOAD")
    print("=" * 60)

    model_path = MODEL_DIR / MODEL_FILE

    if model_path.exists() and not force:
        print(f"✓ Model already exists at: {model_path}")
        print(f"  Size: {model_path.stat().st_size / (1024**3):.2f} GB")
        return str(model_path)

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    print(f"Downloading model from {MODEL_REPO}...")
    print(f"This may take a while depending on your internet connection.")
    print(f"Model size: ~1.5 GB (quantized)")
    print()

    try:
        model_path = hf_hub_download(
            repo_id=MODEL_REPO,
            filename=MODEL_FILE,
            local_dir=MODEL_DIR,
            local_dir_use_symlinks=False
        )
        print(f"\n✓ Model downloaded successfully to: {model_path}")
        return model_path
    except Exception as e:
        print(f"\n✗ Error downloading model: {e}")
        sys.exit(1)


def load_model(model_path):
    """Load the GGUF model using llama-cpp-python"""
    print("\n" + "=" * 60)
    print("LOADING MODEL")
    print("=" * 60)

    try:
        from llama_cpp import Llama

        print(f"Loading model from: {model_path}")
        print("This may take a minute...")

        # Initialize with mobile-friendly settings
        llm = Llama(
            model_path=model_path,
            n_ctx=2048,  # Context window
            n_threads=4,  # Adjust based on your CPU cores
            n_gpu_layers=0,  # CPU only for mobile
            verbose=False
        )

        print("✓ Model loaded successfully!")
        return llm
    except ImportError:
        print("\n✗ Error: llama-cpp-python not installed")
        print("Please run: pip install llama-cpp-python")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Error loading model: {e}")
        sys.exit(1)


def process_audio(audio_input, llm):
    """Process audio input and return transcription"""
    if audio_input is None:
        return "Please provide an audio input."

    try:
        # Note: This is a placeholder for audio processing
        # The actual implementation depends on how LFM2.5-Audio handles audio
        # You may need to preprocess the audio file first

        # For now, return a message indicating the limitation
        return "Audio processing is being set up. The model requires specific audio preprocessing."
    except Exception as e:
        return f"Error processing audio: {str(e)}"


def process_text(text_input, llm):
    """Process text input and generate response"""
    if not text_input or not text_input.strip():
        return "Please enter some text."

    try:
        print(f"Processing text: {text_input[:50]}...")

        response = llm(
            text_input,
            max_tokens=512,
            temperature=0.7,
            top_p=0.9,
            echo=False
        )

        result = response['choices'][0]['text'].strip()
        print(f"Generated response: {result[:50]}...")
        return result
    except Exception as e:
        return f"Error processing text: {str(e)}"


def start_cloudflare_tunnel():
    """Start Cloudflare tunnel for external access"""
    global cloudflared_process

    print("\n" + "=" * 60)
    print("CLOUDFLARE TUNNEL SETUP")
    print("=" * 60)

    try:
        # Check if cloudflared is installed
        result = subprocess.run(
            ["cloudflared", "--version"],
            capture_output=True,
            text=True
        )
        print(f"✓ Cloudflared found: {result.stdout.strip()}")
    except FileNotFoundError:
        print("\n✗ Cloudflared not found!")
        print("To install cloudflared in Termux:")
        print("  pkg install cloudflared")
        print("\nOr download from: https://github.com/cloudflare/cloudflared/releases")
        return None

    try:
        print("\nStarting Cloudflare tunnel on port 7860...")
        cloudflared_process = subprocess.Popen(
            ["cloudflared", "tunnel", "--url", "http://localhost:7860"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1
        )

        # Wait for the tunnel URL
        print("\nWaiting for tunnel URL...")
        for line in cloudflared_process.stderr:
            print(f"  {line.strip()}")
            if "trycloudflare.com" in line:
                # Extract and display the URL
                url = line.split("https://")[1].split()[0]
                public_url = f"https://{url}"
                print("\n" + "=" * 60)
                print(f"✓ Public URL: {public_url}")
                print("=" * 60)
                return public_url

        return None
    except Exception as e:
        print(f"\n✗ Error starting tunnel: {e}")
        return None


def cleanup_tunnel():
    """Cleanup function to stop cloudflared on exit"""
    global cloudflared_process
    if cloudflared_process:
        print("\nStopping Cloudflare tunnel...")
        cloudflared_process.terminate()
        try:
            cloudflared_process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            cloudflared_process.kill()
        print("✓ Tunnel stopped")


def create_ui(llm, use_tunnel=False):
    """Create Gradio web interface"""
    print("\n" + "=" * 60)
    print("STARTING WEB UI")
    print("=" * 60)

    # Register cleanup function
    atexit.register(cleanup_tunnel)
    signal.signal(signal.SIGINT, lambda s, f: sys.exit(0))
    signal.signal(signal.SIGTERM, lambda s, f: sys.exit(0))

    with gr.Blocks(title="LFM2.5-Audio Mobile Runner") as demo:
        gr.Markdown("""
        # 🎤 LFM2.5-Audio Mobile Runner
        Run Liquid AI's LFM-2.5-Audio model on your mobile device
        """)

        with gr.Tab("Audio Transcription"):
            gr.Markdown("### Speech-to-Text")
            with gr.Row():
                with gr.Column():
                    audio_input = gr.Audio(
                        sources=["microphone", "upload"],
                        type="filepath",
                        label="Audio Input"
                    )
                    audio_button = gr.Button("Transcribe", variant="primary")
                with gr.Column():
                    audio_output = gr.Textbox(
                        label="Transcription",
                        lines=5,
                        placeholder="Transcription will appear here..."
                    )

            audio_button.click(
                fn=lambda audio: process_audio(audio, llm),
                inputs=[audio_input],
                outputs=[audio_output]
            )

        with gr.Tab("Text Generation"):
            gr.Markdown("### Text-to-Text Generation")
            with gr.Row():
                with gr.Column():
                    text_input = gr.Textbox(
                        label="Input Text",
                        lines=3,
                        placeholder="Enter your text here..."
                    )
                    text_button = gr.Button("Generate", variant="primary")
                with gr.Column():
                    text_output = gr.Textbox(
                        label="Generated Response",
                        lines=5,
                        placeholder="Response will appear here..."
                    )

            text_button.click(
                fn=lambda text: process_text(text, llm),
                inputs=[text_input],
                outputs=[text_output]
            )

        with gr.Tab("About"):
            gr.Markdown("""
            ### About LFM2.5-Audio

            - **Model**: Liquid AI LFM-2.5-Audio-1.5B (Quantized Q4_0)
            - **Size**: ~1.5GB (optimized for mobile)
            - **Capabilities**: Speech-to-Text, Text-to-Speech, Text Generation
            - **Platform**: Running on mobile device via Termux

            ### System Information

            - **Model Location**: `{}`
            - **Backend**: llama.cpp via Python bindings
            - **Interface**: Gradio Web UI

            ### Usage Tips

            1. Use the microphone or upload audio files for transcription
            2. Generate text responses in the Text Generation tab
            3. The model runs entirely on your device
            4. Processing may take a few seconds depending on input length
            """.format(MODEL_DIR / MODEL_FILE))

    # Start tunnel if requested
    tunnel_url = None
    if use_tunnel:
        tunnel_url = start_cloudflare_tunnel()

    print("\n" + "=" * 60)
    print("Server starting...")
    print("Local URL: http://localhost:7860")
    if tunnel_url:
        print(f"Public URL: {tunnel_url}")
    print("=" * 60)
    print("\nPress Ctrl+C to stop the server")
    print()

    # Launch the interface
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,  # We use cloudflared instead
        show_error=True
    )


def main():
    parser = argparse.ArgumentParser(
        description="Run LFM2.5-Audio model on mobile devices"
    )
    parser.add_argument(
        "--download-only",
        action="store_true",
        help="Only download the model, don't start the UI"
    )
    parser.add_argument(
        "--force-download",
        action="store_true",
        help="Force re-download even if model exists"
    )
    parser.add_argument(
        "--tunnel",
        action="store_true",
        help="Enable Cloudflare tunnel for external access"
    )
    parser.add_argument(
        "--no-ui",
        action="store_true",
        help="Skip UI launch (useful for testing)"
    )

    args = parser.parse_args()

    print("=" * 60)
    print("LFM2.5-AUDIO MOBILE RUNNER")
    print("=" * 60)
    print()

    # Step 1: Download model
    model_path = download_model(force=args.force_download)

    if args.download_only:
        print("\nModel download complete. Exiting.")
        return

    # Step 2: Load model
    llm = load_model(model_path)

    if args.no_ui:
        print("\nModel loaded successfully. Exiting (--no-ui specified).")
        return

    # Step 3: Launch UI
    try:
        create_ui(llm, use_tunnel=args.tunnel)
    except KeyboardInterrupt:
        print("\n\nShutting down gracefully...")
        cleanup_tunnel()
    except Exception as e:
        print(f"\n✗ Error: {e}")
        cleanup_tunnel()
        sys.exit(1)


if __name__ == "__main__":
    main()

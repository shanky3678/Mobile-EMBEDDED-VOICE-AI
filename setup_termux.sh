#!/data/data/com.termux/files/usr/bin/bash

# LFM2.5-Audio Mobile Runner - Termux Setup Script
# This script automates the setup process in Termux

set -e  # Exit on error

echo "======================================================================"
echo "LFM2.5-Audio Mobile Runner - Termux Setup"
echo "======================================================================"
echo ""
echo "This script will install all necessary dependencies."
echo "The process may take 20-30 minutes. Please be patient!"
echo ""
read -p "Press Enter to continue or Ctrl+C to cancel..."

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored output
print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_info() {
    echo -e "${YELLOW}→ $1${NC}"
}

# Check if running in Termux
if [ ! -d "/data/data/com.termux" ]; then
    print_error "This script must be run in Termux!"
    exit 1
fi

print_success "Running in Termux"

# Step 1: Update packages
echo ""
echo "======================================================================"
echo "Step 1: Updating Termux packages"
echo "======================================================================"
print_info "Updating package lists..."
pkg update -y
print_info "Upgrading packages..."
pkg upgrade -y
print_success "Packages updated"

# Step 2: Install system dependencies
echo ""
echo "======================================================================"
echo "Step 2: Installing system dependencies"
echo "======================================================================"
print_info "Installing Python and build tools..."
pkg install -y python python-pip git cmake clang build-essential
print_success "Core packages installed"

print_info "Installing additional dependencies..."
pkg install -y rust binutils libffi openssl
print_success "Additional dependencies installed"

# Step 3: Check Python version
echo ""
echo "======================================================================"
echo "Step 3: Verifying Python installation"
echo "======================================================================"
python_version=$(python --version 2>&1)
print_success "Python installed: $python_version"

# Step 4: Create virtual environment
echo ""
echo "======================================================================"
echo "Step 4: Setting up Python virtual environment"
echo "======================================================================"
if [ -d "venv" ]; then
    print_info "Virtual environment already exists, skipping..."
else
    print_info "Creating virtual environment..."
    python -m venv venv
    print_success "Virtual environment created"
fi

# Step 5: Activate virtual environment and upgrade pip
echo ""
echo "======================================================================"
echo "Step 5: Upgrading pip"
echo "======================================================================"
source venv/bin/activate
print_info "Upgrading pip..."
pip install --upgrade pip
print_success "Pip upgraded"

# Step 6: Install Python dependencies
echo ""
echo "======================================================================"
echo "Step 6: Installing Python dependencies"
echo "======================================================================"
print_info "This step may take 15-20 minutes..."
print_info "Installing requirements from requirements.txt..."

if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
    print_success "Python dependencies installed"
else
    print_error "requirements.txt not found!"
    exit 1
fi

# Step 7: (Optional) Install cloudflared
echo ""
echo "======================================================================"
echo "Step 7: Install Cloudflared (Optional)"
echo "======================================================================"
read -p "Do you want to install cloudflared for external access? (y/n): " install_cf

if [ "$install_cf" = "y" ] || [ "$install_cf" = "Y" ]; then
    print_info "Installing cloudflared..."
    pkg install -y cloudflared
    print_success "Cloudflared installed"
else
    print_info "Skipping cloudflared installation"
fi

# Step 8: Verify installation
echo ""
echo "======================================================================"
echo "Step 8: Verifying installation"
echo "======================================================================"

# Check if main script exists
if [ -f "lfm_audio_app.py" ]; then
    print_success "Main script found: lfm_audio_app.py"
else
    print_error "Main script not found!"
    exit 1
fi

# Check Python packages
print_info "Checking installed packages..."
pip list | grep -E "gradio|llama-cpp-python|huggingface-hub"
print_success "Core packages verified"

# Final message
echo ""
echo "======================================================================"
echo "Setup Complete!"
echo "======================================================================"
echo ""
print_success "Installation completed successfully!"
echo ""
echo "Next steps:"
echo ""
echo "1. Ensure you're in the virtual environment:"
echo "   source venv/bin/activate"
echo ""
echo "2. Download the model (first time only):"
echo "   python lfm_audio_app.py --download-only"
echo ""
echo "3. Run the app:"
echo "   python lfm_audio_app.py"
echo ""
echo "4. Or run with external access:"
echo "   python lfm_audio_app.py --tunnel"
echo ""
echo "For more information, see README.md"
echo ""
echo "======================================================================"

#!/bin/bash
# Installation script for Moode Spectrum Display Service

set -e

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
INSTALL_DIR="/opt/moode-spectrum-display"
SERVICE_NAME="moode-spectrum"

echo "=== Moode Spectrum Display Service Installer ==="
echo "Source directory: $REPO_DIR"
echo "Install directory: $INSTALL_DIR"

# Check if running as root
if [ "$EUID" -ne 0 ]; then
    echo "This script must be run as root"
    exit 1
fi

# Install system dependencies
echo ""
echo "Installing system dependencies..."
apt-get update
apt-get install -y python3 python3-pip alsa-utils xscreensaver

# Create install directory
echo ""
echo "Creating install directory..."
mkdir -p "$INSTALL_DIR"
mkdir -p "$INSTALL_DIR/lib"

# Copy files
echo "Copying files..."
cp -v "$REPO_DIR"/moode_spectrum_service.py "$INSTALL_DIR/"
cp -v "$REPO_DIR"/config.py "$INSTALL_DIR/"
cp -rv "$REPO_DIR"/lib/* "$INSTALL_DIR/lib/"

# Make script executable
chmod +x "$INSTALL_DIR/moode_spectrum_service.py"

# Install Python requirements (if any)
if [ -f "$REPO_DIR/requirements.txt" ]; then
    echo "Installing Python dependencies..."
    pip3 install -r "$REPO_DIR/requirements.txt" || true
fi

# Install systemd service
echo ""
echo "Installing systemd service..."
cp -v "$REPO_DIR/moode-spectrum.service" /etc/systemd/system/
systemctl daemon-reload

# Create log directory
mkdir -p /var/log
touch /var/log/moode-spectrum.log

# Set permissions
echo "Setting permissions..."
chown -R moode:moode "$INSTALL_DIR" 2>/dev/null || true
chmod -R 755 "$INSTALL_DIR"
chmod 644 /etc/systemd/system/moode-spectrum.service

echo ""
echo "=== Installation Complete ==="
echo ""
echo "Next steps:"
echo "1. Edit config.py if needed:"
echo "   sudo nano $INSTALL_DIR/config.py"
echo ""
echo "2. Ensure Peppy is installed at:"
echo "   /opt/peppy/peppy"
echo "   (or update PEPPY_BIN in config.py)"
echo ""
echo "3. Start the service:"
echo "   sudo systemctl start moode-spectrum"
echo ""
echo "4. Check status:"
echo "   sudo systemctl status moode-spectrum"
echo ""
echo "5. View logs:"
echo "   sudo journalctl -u moode-spectrum -f"
echo ""

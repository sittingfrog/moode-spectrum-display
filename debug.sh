#!/bin/bash
# Debug script - run service in debug mode locally

set -e

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$REPO_DIR"

echo "=== Moode Spectrum Display Service - Debug Mode ==="
echo "Working directory: $REPO_DIR"
echo ""
echo "This will run the service in foreground with verbose logging."
echo "Press Ctrl+C to stop."
echo ""

# Set environment
export DISPLAY="${DISPLAY:-:0}"
export PYTHONUNBUFFERED=1

# Run in debug mode
python3 moode_spectrum_service.py --debug

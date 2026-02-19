#!/bin/bash
# Component tests - verify all dependencies are available

echo "=== Moode Spectrum Display Service - Component Test ==="
echo ""

# Test Python
echo "Checking Python 3..."
if command -v python3 &> /dev/null; then
    python3 --version
    echo "✓ Python 3 found"
else
    echo "✗ Python 3 NOT found"
fi
echo ""

# Test ALSA tools
echo "Checking ALSA tools..."
if command -v aplay &> /dev/null; then
    echo "✓ aplay found"
else
    echo "✗ aplay NOT found (install: apt-get install alsa-utils)"
fi

if command -v fuser &> /dev/null; then
    echo "✓ fuser found"
else
    echo "✗ fuser NOT found (usually pre-installed)"
fi
echo ""

# Test X11
echo "Checking X11..."
if command -v xset &> /dev/null; then
    echo "✓ xset found"
else
    echo "✗ xset NOT found (install: apt-get install x11-xserver-utils)"
fi

if [ -n "$DISPLAY" ]; then
    echo "✓ DISPLAY set to: $DISPLAY"
else
    echo "✗ DISPLAY not set (check if X11 is running)"
fi
echo ""

# Test Peppy
echo "Checking Peppy..."
PEPPY_BIN="${1:-/opt/peppy/peppy}"
if [ -x "$PEPPY_BIN" ]; then
    echo "✓ Peppy found at: $PEPPY_BIN"
else
    echo "✗ Peppy NOT found at: $PEPPY_BIN"
    echo "  Set correct path in config.py or pass as argument: $0 /path/to/peppy"
fi
echo ""

# Test ALSA device
echo "Checking ALSA PCM devices..."
aplay -L | head -5
echo ""

# Test display
echo "Testing display power management..."
if xset q &> /dev/null 2>&1; then
    echo "✓ Display accessible"
    xset q | grep -A2 "DPMS"
else
    echo "✗ Cannot access display (check DISPLAY variable)"
fi
echo ""

echo "=== Test Complete ==="

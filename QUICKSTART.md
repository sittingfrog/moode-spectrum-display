# Quick Start Guide

## TL;DR Installation

```bash
cd /tmp
git clone <your-repo-url> moode-spectrum-display
cd moode-spectrum-display

# Run installer (must be root)
sudo bash install.sh

# Check if Peppy is at /opt/peppy/peppy
# If not, edit /opt/moode-spectrum-display/config.py and set PEPPY_BIN

# Start service
sudo systemctl start moode-spectrum

# Check logs
sudo journalctl -u moode-spectrum -f
```

## What It Does

1. **Monitors ALSA** for music playback activity (every 0.5 seconds)
2. **Wakes display** when music starts
3. **Launches Peppy** fullscreen spectrum (1152×864)
4. **Sleeps display** when silence detected (>5 seconds quiet)

## Directory Structure

```
/opt/moode-spectrum-display/
├── moode_spectrum_service.py   # Main daemon
├── config.py                   # Configuration
├── lib/
│   ├── alsa_monitor.py        # ALSA activity detection
│   └── display_manager.py     # Display + Peppy control
└── moode-spectrum.service     # Systemd unit (also in /etc/systemd/system/)
```

## Configuration

Edit `/opt/moode-spectrum-display/config.py`:

```python
# Display dimensions
DISPLAY_WIDTH = 1152
DISPLAY_HEIGHT = 864

# Peppy path
PEPPY_BIN = "/opt/peppy/peppy"

# Silence timeout before sleeping (seconds)
MUSIC_SILENCE_TIMEOUT = 5

# Logging
LOG_LEVEL = "INFO"  # or DEBUG for verbose
LOG_FILE = "/var/log/moode-spectrum.log"
```

## Common Commands

```bash
# Start/stop/restart service
sudo systemctl start moode-spectrum
sudo systemctl stop moode-spectrum
sudo systemctl restart moode-spectrum

# Check status
sudo systemctl status moode-spectrum

# View logs
sudo journalctl -u moode-spectrum -f
sudo journalctl -u moode-spectrum -n 100

# Enable on boot
sudo systemctl enable moode-spectrum

# Disable on boot
sudo systemctl disable moode-spectrum
```

## Troubleshooting

### Service won't start

```bash
sudo journalctl -u moode-spectrum -n 50
# Check for missing Peppy binary or ALSA errors
```

### Spectrum not showing

1. Verify Peppy path: `ls -la /opt/peppy/peppy`
2. Check display: `echo $DISPLAY` (should be `:0`)
3. Test Peppy manually:
   ```bash
   export DISPLAY=:0
   /opt/peppy/peppy --display 1152x864 --fullscreen
   ```

### Music not detected

```bash
# Verify music is playing
sudo fuser /dev/snd/pcm*p

# Check Moode is running
pgrep -f moode

# Test ALSA directly
aplay -L
```

### Display not waking

```bash
# Test xset
xset -display :0 dpms force on

# Check DPMS is enabled
xset -display :0 q | grep DPMS
```

## Debug Mode

For development/troubleshooting:

```bash
cd /opt/moode-spectrum-display
python3 moode_spectrum_service.py --debug
```

This prints verbose logs to console. Press Ctrl+C to exit.

## For Developers

See `DEVELOPMENT.md` for architecture, testing, and contribution guidelines.

## Support

- Check logs: `sudo journalctl -u moode-spectrum -f`
- Run tests: `./test_components.sh`
- See `README.md` for full documentation

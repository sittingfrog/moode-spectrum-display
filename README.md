# Moode Spectrum Display Service

A standalone systemd service for Raspberry Pi that monitors ALSA audio activity and displays Peppy's 3.5 spectrum visualizer in fullscreen when music is playing.

**Features:**
- Monitors ALSA PCM devices for playback activity
- Automatically wakes display when music starts
- Displays fullscreen Peppy 3.5 spectrum (1152×864)
- Sleeps display when music stops
- Completely independent from Moode
- Lightweight Python daemon with systemd integration

## Requirements

- Raspberry Pi (4+ recommended for 1152×864 spectrum)
- Moode Audio Server installed
- Peppy 3.5 spectrum visualizer compiled
- `amixer` / ALSA utilities
- Python 3.8+
- `xscreensaver` or similar for display power management

## Installation

### 1. Clone & Setup

```bash
git clone <repo-url> /opt/moode-spectrum-display
cd /opt/moode-spectrum-display
```

### 2. Install Dependencies

```bash
sudo apt-get update
sudo apt-get install -y python3 python3-pip alsa-utils xscreensaver
pip3 install -r requirements.txt
```

### 3. Install Peppy 3.5

Follow Peppy's setup: https://github.com/project-owner/peppy

Place the compiled binary at `/opt/peppy/peppy` or adjust `PEPPY_BIN` in `config.py`.

### 4. Create Systemd Service

```bash
sudo cp moode-spectrum.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable moode-spectrum
sudo systemctl start moode-spectrum
```

### 5. Configure (Optional)

Edit `config.py` to customize:
- ALSA device to monitor
- Display power settings
- Peppy spectrum dimensions

## Architecture

```
alsa_monitor.py (daemon)
  ├── Listens to ALSA PCM playback
  ├── Detects music activity
  └── Triggers display/spectrum management

display_manager.py
  ├── Wakes display (xset dpms force on)
  ├── Launches Peppy fullscreen
  └── Sleeps display (xset dpms force off)
```

## Logs

```bash
# View service logs
sudo journalctl -u moode-spectrum -f

# Check service status
sudo systemctl status moode-spectrum
```

## Troubleshooting

**Spectrum not showing?**
- Verify Peppy binary path: `which peppy` or `/opt/peppy/peppy`
- Check ALSA device: `aplay -L`
- Ensure X11 is running: `echo $DISPLAY`

**Display not waking?**
- Test manually: `xset dpms force on`
- Check DPMS settings: `xset q`

**ALSA not detecting music?**
- List PCM devices: `amixer scontrols`
- Check active device: `aplay -L` or `arecord -L`

## Development

```bash
# Run locally (not as service)
python3 moode_spectrum_service.py --debug

# Monitor ALSA in real-time
python3 -c "from lib.alsa_monitor import monitor_device; monitor_device('default', debug=True)"
```

## License

MIT

# Development Guide

## Quick Start

### 1. Test Dependencies

```bash
chmod +x test_components.sh
./test_components.sh /path/to/your/peppy
```

### 2. Run in Debug Mode

```bash
chmod +x debug.sh
./debug.sh
```

This runs the service in the foreground with verbose logging.

### 3. Monitor in Another Terminal

```bash
# Watch ALSA activity
watch -n 0.5 'fuser /dev/snd/pcm*p 2>/dev/null || echo "No activity"'

# Check Peppy process
ps aux | grep peppy
```

## Architecture

### Flow Diagram

```
SpectrumService (main loop)
    ├── ALSAMonitor.check_activity()
    │   ├── fuser /dev/snd/pcm*p  (detect active playback)
    │   └── OR amixer get Master    (fallback)
    │
    └── DisplayManager
        ├── wake_display()  → xset dpms force on
        ├── start_spectrum() → subprocess.Popen(peppy)
        ├── stop_spectrum()  → peppy.terminate()
        └── sleep_display()  → xset dpms force off
```

### Key Files

- **moode_spectrum_service.py** - Main service loop and signal handling
- **lib/alsa_monitor.py** - ALSA activity detection
- **lib/display_manager.py** - Display + Peppy lifecycle management
- **config.py** - All configuration (device, dimensions, timeouts, paths)

## Testing Manually

### Simulate Music Playing

```bash
# Generate a test tone to PCM device
speaker-test -t wav -c 2 -r 44100 -l 1

# In another terminal, check if fuser detects it
fuser /dev/snd/pcm*p
```

### Test Display Power

```bash
# Wake display
xset -display :0 dpms force on

# Check DPMS state
xset -display :0 q

# Sleep display
xset -display :0 dpms force off
```

### Test Peppy Launch

```bash
export DISPLAY=:0
/opt/peppy/peppy --display 1152x864 --fullscreen
```

## Troubleshooting Development

### Service Not Starting

```bash
# Check systemd status
sudo systemctl status moode-spectrum
sudo journalctl -u moode-spectrum -n 50

# Run in debug mode
./debug.sh
```

### ALSA Not Detecting Music

1. Verify Moode is using ALSA:
   ```bash
   aplay -L | grep -i moode
   pgrep -f moode
   ```

2. Check active device:
   ```bash
   fuser /dev/snd/pcm*p
   ps aux | grep -i "alsa\|mpd\|moode"
   ```

3. Try fallback amixer method in config

### Peppy Not Starting

1. Verify binary exists:
   ```bash
   ls -la /opt/peppy/peppy
   ```

2. Try running directly:
   ```bash
   export DISPLAY=:0
   /opt/peppy/peppy --display 1152x864 --fullscreen
   ```

3. Check Peppy logs (if available)

### Display Not Waking

1. Check DPMS is enabled:
   ```bash
   xset -display :0 q | grep DPMS
   ```

2. Test xset manually:
   ```bash
   xset -display :0 dpms force on
   ```

3. Check X11 permissions (user running service must have display access)

## Environment Variables

When running as systemd service:

```ini
DISPLAY=:0
XAUTHORITY=/home/moode/.Xauthority  # Adjust to your user
```

For local testing:
```bash
export DISPLAY=:0
export XAUTHORITY=$HOME/.Xauthority
```

## Performance Considerations

- **Poll interval**: 0.5s strikes balance between responsiveness and CPU usage
- **Silence timeout**: 5s before sleeping (tune in config.py)
- **Peppy overhead**: Minimal if running at native resolution; avoid rescaling

## Logging

All logs go to syslog/journalctl:

```bash
# Follow in real-time
sudo journalctl -u moode-spectrum -f

# View last 50 lines
sudo journalctl -u moode-spectrum -n 50

# Filter by level
sudo journalctl -u moode-spectrum --priority=err
```

## Contributing

1. Follow the existing code style
2. Add docstrings to new functions/classes
3. Test with `./debug.sh` before committing
4. Update README.md if adding features

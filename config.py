# Configuration for Moode Spectrum Display Service

import os

# ALSA Configuration
ALSA_DEVICE = "default"  # ALSA PCM device to monitor
ALSA_POLL_INTERVAL = 0.5  # seconds between activity checks

# Display Configuration
DISPLAY_WIDTH = 1152
DISPLAY_HEIGHT = 864
DISPLAY = ":0"  # X11 display (usually :0 on Pi)

# Peppy Spectrum Configuration
PEPPY_BIN = "/opt/peppy/peppy"  # Path to compiled Peppy binary
PEPPY_ARGS = [
    "--display", f"{DISPLAY_WIDTH}x{DISPLAY_HEIGHT}",
    "--fullscreen",
]

# Power Management
DPMS_ENABLED = True
DPMS_STANDBY = 300  # seconds before display sleep (0 = disabled)
DPMS_SUSPEND = 600  # seconds before deeper sleep
MUSIC_SILENCE_TIMEOUT = 5  # seconds of silence before sleeping display

# Logging
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR
LOG_FILE = "/var/log/moode-spectrum.log"
LOG_MAX_BYTES = 5242880  # 5MB
LOG_BACKUP_COUNT = 3

# Service
PIDFILE = "/var/run/moode-spectrum.pid"
USER = "moode"  # User to run as (or "root")

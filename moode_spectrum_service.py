#!/usr/bin/env python3
"""
Moode Spectrum Display Service

Monitors ALSA audio activity and manages display/visualizer.
Runs as systemd service on Raspberry Pi.
"""

import os
import sys
import time
import signal
import logging
import subprocess
import argparse
from pathlib import Path
from logging.handlers import RotatingFileHandler

# Add lib directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))

from alsa_monitor import ALSAMonitor
from display_manager import DisplayManager
from config import (
    LOG_LEVEL, LOG_FILE, LOG_MAX_BYTES, LOG_BACKUP_COUNT,
    ALSA_DEVICE, MUSIC_SILENCE_TIMEOUT, PEPPY_BIN
)


class SpectrumService:
    def __init__(self, debug=False):
        self.debug = debug
        self.logger = self._setup_logging()
        self.running = True
        self.music_playing = False
        self.silence_counter = 0
        
        # Initialize components
        self.alsa_monitor = ALSAMonitor(ALSA_DEVICE, self.logger)
        self.display_manager = DisplayManager(self.logger)
        
        # Register signal handlers
        signal.signal(signal.SIGTERM, self._handle_signal)
        signal.signal(signal.SIGINT, self._handle_signal)
        
        self.logger.info("Spectrum Service initialized")
    
    def _setup_logging(self):
        """Configure logging to file and console."""
        logger = logging.getLogger('moode-spectrum')
        logger.setLevel(getattr(logging, LOG_LEVEL))
        
        # Console handler (always enabled for debug)
        if self.debug:
            console_handler = logging.StreamHandler(sys.stdout)
            console_handler.setLevel(logging.DEBUG)
            formatter = logging.Formatter(
                '%(asctime)s [%(levelname)s] %(message)s'
            )
            console_handler.setFormatter(formatter)
            logger.addHandler(console_handler)
        
        # File handler
        if not self.debug and LOG_FILE:
            os.makedirs(os.path.dirname(LOG_FILE) or '.', exist_ok=True)
            file_handler = RotatingFileHandler(
                LOG_FILE,
                maxBytes=LOG_MAX_BYTES,
                backupCount=LOG_BACKUP_COUNT
            )
            file_handler.setLevel(getattr(logging, LOG_LEVEL))
            formatter = logging.Formatter(
                '%(asctime)s [%(levelname)s] %(message)s'
            )
            file_handler.setFormatter(formatter)
            logger.addHandler(file_handler)
        
        return logger
    
    def _handle_signal(self, signum, frame):
        """Handle graceful shutdown."""
        self.logger.info(f"Received signal {signum}, shutting down...")
        self.running = False
    
    def run(self):
        """Main service loop."""
        self.logger.info("Starting main loop...")
        
        try:
            while self.running:
                # Check ALSA for music activity
                is_active = self.alsa_monitor.check_activity()
                
                if is_active:
                    self.silence_counter = 0
                    
                    if not self.music_playing:
                        self.logger.info("Music detected, waking display and starting spectrum")
                        self.music_playing = True
                        self.display_manager.wake_display()
                        self.display_manager.start_spectrum()
                else:
                    self.silence_counter += 1
                    
                    if self.music_playing and self.silence_counter >= MUSIC_SILENCE_TIMEOUT:
                        self.logger.info("Silence detected, sleeping display and stopping spectrum")
                        self.music_playing = False
                        self.display_manager.stop_spectrum()
                        self.display_manager.sleep_display()
                        self.silence_counter = 0
                
                time.sleep(0.5)
        
        except KeyboardInterrupt:
            self.logger.info("Interrupted")
        except Exception as e:
            self.logger.error(f"Fatal error: {e}", exc_info=True)
        finally:
            self.shutdown()
    
    def shutdown(self):
        """Clean shutdown."""
        self.logger.info("Shutting down...")
        
        # Stop spectrum and sleep display
        if self.music_playing:
            self.display_manager.stop_spectrum()
            self.display_manager.sleep_display()
        
        # Clean up ALSA monitor
        self.alsa_monitor.cleanup()
        
        self.logger.info("Spectrum Service stopped")


def main():
    parser = argparse.ArgumentParser(
        description='Moode Spectrum Display Service'
    )
    parser.add_argument('--debug', action='store_true', help='Debug mode (verbose logging)')
    args = parser.parse_args()
    
    service = SpectrumService(debug=args.debug)
    service.run()


if __name__ == '__main__':
    main()

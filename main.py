"""
BatteryAlert - Windows Battery Notification Application
Main entry point for the application.
"""

import sys
import logging
from src.battery_monitor import BatteryMonitor
from src.system_tray import SystemTrayApp

def setup_logging():
    """Configure logging for the application."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('battery_alert.log'),
            logging.StreamHandler(sys.stdout)
        ]
    )

def main():
    """Main application entry point."""
    setup_logging()
    logger = logging.getLogger(__name__)
    
    try:
        logger.info("Starting BatteryAlert application...")
        
        # Initialize battery monitor
        battery_monitor = BatteryMonitor()
        
        # Initialize system tray application
        tray_app = SystemTrayApp(battery_monitor)
        
        # Start the application
        tray_app.run()
        
    except KeyboardInterrupt:
        logger.info("Application interrupted by user")
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise
    finally:
        logger.info("BatteryAlert application stopped")

if __name__ == "__main__":
    main()
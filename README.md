# BatteryAlert - Windows Battery Notification App

A Python-based application for monitoring battery levels and providing notifications on Windows.

## Features

- Real-time battery monitoring
- Configurable low battery notifications
- Critical battery alerts
- **Battery fully charged (100%) notifications**
- System tray integration
- Customizable alert thresholds
- Windows toast notifications

## Requirements

- Python 3.8+
- Windows 10/11
- Required packages (see requirements.txt)

## Installation

1. Clone or download this repository
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Run the application:
   ```
   python main.py
   ```

## Usage

The application runs in the system tray and monitors your battery level continuously. You will receive notifications for:

- ⚠️ **Low Battery** (20%): Warning to connect charger
- 🚨 **Critical Battery** (10%): Urgent alert to connect charger immediately
- 🔌 **Charging Started**: When you plug in the charger
- 🔋 **Charger Disconnected**: When you unplug the charger  
- ✅ **Fully Charged** (100%): When battery reaches 100% - you can unplug!

## Project Structure

```
BatteryAlert/
├── main.py              # Main application entry point
├── src/                 # Source code
│   ├── __init__.py
│   ├── battery_monitor.py    # Battery monitoring logic
│   ├── notification_manager.py  # Notification handling
│   ├── system_tray.py   # System tray integration
│   └── config_manager.py    # Configuration management
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Configuration

Battery alert thresholds and notification preferences can be customized by modifying the source code in `src/battery_monitor.py`.

## License

MIT License
"""
Simple Battery Monitor with Console Output
This version shows battery status in the console so you can see it working
"""

import time
import psutil
import logging

def monitor_battery():
    """Simple battery monitor that prints to console"""
    print("🔋 BatteryAlert - Console Version")
    print("=" * 40)
    print("Monitoring your battery... Press Ctrl+C to stop")
    print()
    
    last_percent = None
    last_plugged = None
    
    while True:
        try:
            # Get battery status
            battery = psutil.sensors_battery()
            if battery is None:
                print("❌ No battery detected")
                return
                
            percent = battery.percent
            plugged = battery.power_plugged
            
            # Show current status
            status = "🔌 Charging" if plugged else "🔋 On Battery"
            print(f"🔋 Battery: {percent}% - {status}")
            
            # Check for notifications
            if last_percent is not None:
                # Charging started
                if last_plugged == False and plugged == True:
                    print("🔌 NOTIFICATION: Charging started!")
                    
                # Charging stopped
                elif last_plugged == True and plugged == False:
                    print("🔋 NOTIFICATION: Charger disconnected!")
                    
                # Fully charged (100%)
                if plugged and percent == 100 and last_percent < 100:
                    print("✅ NOTIFICATION: Battery fully charged (100%)! You can unplug the charger.")
                    
                # Low battery
                elif not plugged and percent <= 20 and last_percent > 20:
                    print("⚠️ NOTIFICATION: Low battery warning!")
                    
                # Critical battery
                elif not plugged and percent <= 10 and last_percent > 10:
                    print("🚨 NOTIFICATION: Critical battery! Connect charger immediately!")
            
            last_percent = percent
            last_plugged = plugged
            
            # Wait 10 seconds
            time.sleep(10)
            
        except KeyboardInterrupt:
            print("\n👋 BatteryAlert stopped by user")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            time.sleep(10)

if __name__ == "__main__":
    monitor_battery()
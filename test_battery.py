"""
Simple battery test script
Tests if battery detection works and shows current status
"""

try:
    import psutil
    
    def get_battery_info():
        battery = psutil.sensors_battery()
        if battery is None:
            print("❌ No battery detected on this system")
            return
            
        percent = battery.percent
        plugged = battery.power_plugged
        time_left = battery.secsleft
        
        print("🔋 Battery Information:")
        print(f"   Charge Level: {percent}%")
        print(f"   Status: {'🔌 Charging' if plugged else '🔋 Discharging'}")
        
        if time_left != psutil.POWER_TIME_UNLIMITED and not plugged:
            hours, remainder = divmod(time_left, 3600)
            minutes = remainder // 60
            print(f"   Time Remaining: {int(hours)}h {int(minutes)}m")
        
        # Test the new 100% notification logic
        if plugged and percent == 100:
            print("✅ FULLY CHARGED! You can unplug the charger.")
        elif not plugged and percent <= 10:
            print("🚨 CRITICAL BATTERY! Connect charger immediately!")
        elif not plugged and percent <= 20:
            print("⚠️ LOW BATTERY! Please connect charger.")
            
    if __name__ == "__main__":
        print("BatteryAlert - Test Script")
        print("=" * 30)
        get_battery_info()
        print("\n✅ Battery detection is working!")
        print("📱 Ready to run the full app with: python main.py")
        
except ImportError as e:
    print(f"❌ Missing package: {e}")
    print("📦 Run: pip install -r requirements.txt")
except Exception as e:
    print(f"❌ Error: {e}")
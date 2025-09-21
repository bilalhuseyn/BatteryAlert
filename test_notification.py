"""
Test 100% Battery Notification with Sound
This script simulates what happens when your battery reaches 100%
"""

def test_100_percent_notification():
    """Test the 100% battery notification"""
    print("🔋 Testing 100% Battery Notification")
    print("=" * 40)
    
    # Import notification manager
    try:
        from src.notification_manager import NotificationManager
        
        # Create notification manager
        notif_manager = NotificationManager()
        
        # Simulate 100% battery data
        battery_data = {
            "present": True,
            "percent": 100,
            "power_plugged": True,
            "time_left": None
        }
        
        print("🎯 Simulating 100% battery notification...")
        print("You should see:")
        print("  1. 📱 Windows toast notification")
        print("  2. 🔊 System sound alert")
        print()
        
        # Trigger the 100% notification
        notif_manager.handle_fully_charged(battery_data)
        
        print("✅ Notification sent!")
        print("📋 Check your notification area (bottom-right corner)")
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Make sure you're running from the BatteryAlert directory")
    except Exception as e:
        print(f"❌ Error: {e}")

def test_sound_only():
    """Test just the sound component"""
    print("\n🔊 Testing sound component...")
    try:
        import winsound
        print("Playing notification sound...")
        winsound.MessageBeep(winsound.MB_ICONINFORMATION)
        print("✅ Sound played successfully!")
    except Exception as e:
        print(f"❌ Sound error: {e}")

if __name__ == "__main__":
    test_100_percent_notification()
    test_sound_only()
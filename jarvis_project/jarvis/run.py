"""
JARVIS Launcher - WiFi support ke saath
Usage:
  python run.py              → USB se start karo
  python run.py --wifi IP    → WiFi se start karo
"""

import sys
import argparse

# ─── WiFi argument parse karo ────────────────────────
parser = argparse.ArgumentParser(description="JARVIS - Android AI Assistant")
parser.add_argument("--wifi", type=str, help="Phone ka WiFi IP address")
parser.add_argument("--port", type=int, default=5555, help="ADB port (default: 5555)")
args = parser.parse_args()

print("""
+----------------------------------------+
|       J A R V I S  STARTING...         |
|       Your Android AI Assistant        |
+----------------------------------------+
""")

from jarvis_main import Jarvis

jarvis = Jarvis()

# WiFi connect karo agar IP diya hai
if args.wifi:
    print(f"📡 WiFi mode: {args.wifi}:{args.port}")
    jarvis.android.connect_wifi(args.wifi, args.port)
    if jarvis.android.connected:
        jarvis.speak(f"WiFi se connect ho gaya sir, IP {args.wifi}")
    else:
        jarvis.speak("WiFi se connect nahi hua sir, USB try karein.")

try:
    jarvis.run()
except KeyboardInterrupt:
    jarvis.stop()

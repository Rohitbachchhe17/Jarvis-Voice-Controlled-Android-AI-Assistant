"""
Android Controller - ADB (Android Debug Bridge) se phone control karo
Requirements:
  1. ADB install hona chahiye PC pe
  2. Phone pe Developer Options ON karo
  3. USB Debugging ON karo
  4. USB se ya WiFi se connect karo
"""

import subprocess
import time
import os
import json


# ─── POPULAR APPS KE PACKAGE NAMES ──────────────────
APP_PACKAGES = {
    # Social Media
    "whatsapp":       "com.whatsapp",
    "instagram":      "com.instagram.android",
    "facebook":       "com.facebook.katana",
    "twitter":        "com.twitter.android",
    "telegram":       "org.telegram.messenger",
    "snapchat":       "com.snapchat.android",
    "youtube":        "com.google.android.youtube",
    "tiktok":         "com.zhiliaoapp.musically",
    "linkedin":       "com.linkedin.android",
    
    # Google Apps
    "gmail":          "com.google.android.gm",
    "maps":           "com.google.android.apps.maps",
    "chrome":         "com.android.chrome",
    "drive":          "com.google.android.apps.docs",
    "photos":         "com.google.android.apps.photos",
    "meet":           "com.google.android.apps.tachyon",
    "calendar":       "com.google.android.calendar",
    "play store":     "com.android.vending",
    
    # Entertainment
    "netflix":        "com.netflix.mediaclient",
    "spotify":        "com.spotify.music",
    "amazon":         "com.amazon.mShop.android.shopping",
    "hotstar":        "in.startv.hotstar",
    "jio cinema":     "com.jio.jiocinema",
    "mx player":      "com.mxtech.videoplayer.ad",
    "vlc":            "org.videolan.vlc",
    
    # Payments
    "phonepe":        "com.phonepe.app",
    "gpay":           "com.google.android.apps.nbu.paisa.user",
    "paytm":          "net.one97.paytm",
    
    # Utility
    "calculator":     "com.google.android.calculator",
    "camera":         "com.android.camera2",
    "settings":       "com.android.settings",
    "files":          "com.google.android.apps.nbu.files",
    "clock":          "com.google.android.deskclock",
    "contacts":       "com.google.android.contacts",
    "phone":          "com.google.android.dialer",
    "messages":       "com.google.android.apps.messaging",
    "gallery":        "com.google.android.apps.photos",
    
    # News
    "inshorts":       "com.nis.sumari",
    "daily hunt":     "com.eterno",
    
    # Music
    "spotify":        "com.spotify.music",
    "music":          "com.google.android.apps.youtube.music",
    "youtube music":  "com.google.android.apps.youtube.music",
    "jio saavn":      "com.jio.media.jiobeats",
    "notes":          "com.miui.notes", # Default for MIUI
    "google notes":   "com.google.android.keep",
    "notepad":        "com.android.notes",
}


class AndroidController:
    def __init__(self):
        self.adb_path = self._find_adb()
        self.connected = False
        self.connect()

    # ─── ADB SETUP ───────────────────────────────────
    def _find_adb(self) -> str:
        """ADB ka path dhundho"""
        # Common locations
        locations = [
            r"C:\platform-tools\adb.exe",
            "adb",  # If in PATH
            r"C:\Android\platform-tools\adb.exe",
            os.path.expanduser("~/platform-tools/adb"),
        ]
        for path in locations:
            try:
                result = subprocess.run([path, "version"], 
                                      capture_output=True, timeout=3)
                if result.returncode == 0:
                    print(f"[OK] ADB mila: {path}")
                    return path
            except Exception:
                continue
        
        print("[WARN] ADB nahi mila! Platform Tools install karein.")
        print("   Download: https://developer.android.com/studio/releases/platform-tools")
        return "adb"  # Try anyway

    def _run_adb(self, command: list, timeout: int = 10) -> str:
        """ADB command chalao"""
        try:
            # DEBUG: Print the command being sent
            cmd_str = " ".join(command)
            # print(f"[DEBUG] Running: adb {cmd_str}") 
            
            result = subprocess.run(
                [self.adb_path] + command,
                capture_output=True,
                text=True,
                timeout=timeout
            )
            
            if result.stderr:
                print(f"[ERROR] ADB: {result.stderr.strip()}")
            
            return result.stdout.strip()
        except subprocess.TimeoutExpired:
            print("[ERROR] ADB: Timeout")
            return "timeout"
        except Exception as e:
            print(f"[ERROR] ADB: {e}")
            return f"error: {e}"

    def connect(self):
        """Phone se connect karo"""
        print("[Phone] Android phone dhundh raha hoon...")
        
        output = self._run_adb(["devices"])
        lines = output.split("\n")
        
        devices = [l for l in lines[1:] if "device" in l and "offline" not in l]
        
        if devices:
            self.connected = True
            device_id = devices[0].split()[0]
            print(f"[OK] Phone connected: {device_id}")
        else:
            self.connected = False
            print("[WARN] Phone nahi mila! USB Debug karo ya WiFi se connect karo.")
            print("   WiFi connect karne ke liye: python jarvis_main.py --wifi 192.168.x.x")

    def connect_wifi(self, ip: str, port: int = 5555):
        """WiFi se connect karo"""
        print(f"[WiFi] WiFi se connect ho raha hoon: {ip}:{port}")
        output = self._run_adb(["connect", f"{ip}:{port}"])
        if "connected" in output.lower():
            self.connected = True
            print(f"[OK] WiFi connect: {ip}")
            return True
        print(f"[ERROR] Connect nahi hua: {output}")
        return False

    # ─── CALLS ───────────────────────────────────────
    def make_call(self, name: str):
        """
        Contact dhundho aur call lagao.
        ADB se direct call lagana possible hai.
        """
        if not self.connected:
            print("❌ Phone connected nahi hai")
            return
        
        # Phone dialer kholo with contact name
        # ADB intent se call
        intent = f"android.intent.action.CALL"
        
        # Pehle contacts dhundho
        contact_number = self._find_contact(name)
        
        if contact_number:
            print(f"[Call] {name} ko call laga raha hoon: {contact_number}")
            self._run_adb([
                "shell", "am", "start",
                "-a", "android.intent.action.CALL",
                "-d", f"tel:{contact_number}"
            ])
        else:
            # Directly dial pe naam se dhundho
            print(f"[Call] Contacts mein {name} dhundh raha hoon...")
            self._run_adb([
                "shell", "am", "start",
                "-a", "android.intent.action.DIAL",
                "-d", f"tel:"
            ])
            time.sleep(1)
            # Contact name type karo
            self._type_text(name)

    def _find_contact(self, name: str) -> str:
        """Contact database se number dhundho"""
        query = (
            f"content query --uri content://contacts/phones "
            f"--projection display_name:number "
            f"--where \"display_name LIKE '%{name}%'\""
        )
        output = self._run_adb(["shell"] + query.split())
        
        # Parse output
        lines = output.split("\n")
        for line in lines:
            if "number=" in line.lower():
                number = line.split("number=")[-1].split(",")[0].strip()
                if number:
                    return number.replace(" ", "").replace("-", "")
        return ""

    # ─── WHATSAPP ────────────────────────────────────
    def open_whatsapp(self, name: str = "", message: str = ""):
        """WhatsApp pe contact ko message karo"""
        if not self.connected:
            return
        
        if name:
            contact_number = self._find_contact(name)
            if contact_number:
                print(f"[Phone] Sending WhatsApp message to {name}")
                # WhatsApp message deep link
                url = f"https://api.whatsapp.com/send?phone={contact_number}"
                if message:
                    url += f"&text={message.replace(' ', '%20')}"
                
                self._run_adb([
                    "shell", "am", "start",
                    "-a", "android.intent.action.VIEW",
                    "-d", url
                ])
                
                if message:
                    time.sleep(2)
                    # Press the send button in WhatsApp (usually at specific coordinates or via Enter)
                    # Most phones send on Enter key if enabled, or we can use tap
                    self._run_adb(["shell", "input", "keyevent", "22"]) # Right
                    self._run_adb(["shell", "input", "keyevent", "22"]) # Right
                    self._run_adb(["shell", "input", "keyevent", "66"]) # Enter
                return
        
        # Sirf WhatsApp kholo - using a more direct intent
        print("[Phone] Opening WhatsApp Main...")
        self._run_adb([
            "shell", "am", "start", "-n", "com.whatsapp/com.whatsapp.Main"
        ])

    # ─── APP CONTROL ─────────────────────────────────
    def open_app(self, package_name: str):
        """Package name se app kholo"""
        if not self.connected:
            print("[ERROR] Phone connected nahi hai")
            return
        
        # Pehle screen jagao agar band hai
        self._run_adb(["shell", "input", "keyevent", "KEYCODE_WAKEUP"])
        time.sleep(0.5)
        
        print(f"[Phone] Force Launching app: {package_name}")
        
        # Method 1: Monkey (General)
        output = self._run_adb([
            "shell", "monkey", "-p", package_name, 
            "-c", "android.intent.category.LAUNCHER", "1"
        ])
        
        # Method 2: Dynamic Activity Resolution (Powerful)
        if "error" in output.lower() or "aborted" in output.lower():
            # Try to find the main activity name
            activity_data = self._run_adb(["shell", "cmd", "package", "resolve-activity", "--brief", package_name])
            if activity_data and "/" in activity_data:
                activity = activity_data.split("\n")[-1].strip()
                self._run_adb(["shell", "am", "start", "-n", activity])
            else:
                # Last resort fallback
                self._run_adb(["shell", "am", "start", package_name])
            
        print(f"[OK] App open command sent: {package_name}")

    def open_app_by_name(self, app_name: str):
        """App ka naam se open karo"""
        app_name_lower = app_name.lower().strip()
        
        # Known packages mein dhundho
        for key, package in APP_PACKAGES.items():
            if key in app_name_lower or app_name_lower in key:
                self.open_app(package)
                return
        
        # Fuzzy match try karo
        for key, package in APP_PACKAGES.items():
            words = key.split()
            if any(word in app_name_lower for word in words):
                self.open_app(package)
                return
        
        print(f"[WARN] '{app_name}' app nahi mila. Package name add karein APP_PACKAGES mein.")

    # ─── SCREENSHOT ──────────────────────────────────
    def take_screenshot(self):
        """Screenshot lo aur PC pe save karo"""
        if not self.connected:
            return
        
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        phone_path = f"/sdcard/jarvis_screenshot_{timestamp}.png"
        pc_path = f"screenshot_{timestamp}.png"
        
        # Phone pe screenshot lo
        self._run_adb(["shell", "screencap", "-p", phone_path])
        time.sleep(0.5)
        
        # PC pe copy karo
        self._run_adb(["pull", phone_path, pc_path])
        time.sleep(0.5)
        
        # Phone se delete karo
        self._run_adb(["shell", "rm", phone_path])
        
        print(f"[Camera] Screenshot saved: {pc_path}")
        
        # Windows pe open karo
        if os.name == "nt":
            os.startfile(pc_path)

    # ─── VOLUME ──────────────────────────────────────
    def adjust_volume(self, action: str):
        """Volume control"""
        if not self.connected:
            return
        
        keycode_map = {
            "up":   "KEYCODE_VOLUME_UP",
            "down": "KEYCODE_VOLUME_DOWN",
            "mute": "KEYCODE_VOLUME_MUTE",
        }
        
        keycode = keycode_map.get(action, "KEYCODE_VOLUME_UP")
        
        # Multiple presses for noticeable change
        times = 3 if action in ("up", "down") else 1
        for _ in range(times):
            self._run_adb(["shell", "input", "keyevent", keycode])
            time.sleep(0.1)

    # ─── BATTERY ─────────────────────────────────────
    def get_battery(self) -> str:
        """Battery percentage"""
        if not self.connected:
            return ""
        
        output = self._run_adb(["shell", "dumpsys", "battery"])
        for line in output.split("\n"):
            if "level:" in line.lower():
                level = line.split(":")[-1].strip()
                return level
        return ""

    # ─── NOTIFICATIONS ───────────────────────────────
    def show_notifications(self):
        """Notification bar kholo"""
        if not self.connected:
            return
        self._run_adb(["shell", "cmd", "statusbar", "expand-notifications"])

    # ─── TYPING ──────────────────────────────────────
    def _type_text(self, text: str):
        """Phone pe text type karo"""
        # Spaces ko %s se replace karo ADB ke liye
        text_escaped = text.replace(" ", "%s").replace("'", "\\'")
        self._run_adb(["shell", "input", "text", text_escaped])

    # ─── HOME / BACK ─────────────────────────────────
    def press_home(self):
        self._run_adb(["shell", "input", "keyevent", "KEYCODE_HOME"])

    def press_back(self):
        self._run_adb(["shell", "input", "keyevent", "KEYCODE_BACK"])

    def lock_phone(self):
        self._run_adb(["shell", "input", "keyevent", "KEYCODE_POWER"])

    def unlock_phone(self):
        self._run_adb(["shell", "input", "keyevent", "KEYCODE_POWER"])
        time.sleep(0.5)
        self._run_adb(["shell", "input", "swipe", "540", "1600", "540", "800"])
    def send_sms(self, name: str, message: str):
        """SMS bhejo"""
        if not self.connected:
            return
            
        number = self._find_contact(name)
        if not number:
            # Agar contact list mein nahi hai, toh as-is use karo (maybe number bola ho)
            number = name
            
        print(f"[Phone] Sending SMS to {number}")
        
        # Open SMS app with number and message
        self._run_adb([
            "shell", "am", "start", "-a", "android.intent.action.SENDTO", 
            "-d", f"smsto:{number}", "--es", "sms_body", message, "--ez", "exit_on_sent", "true"
        ])
        
        time.sleep(2)
        # Press Send button (Keyevent 66 often works, or tap)
        self._run_adb(["shell", "input", "keyevent", "22"]) # Right
        self._run_adb(["shell", "input", "keyevent", "66"]) # Enter
        print(f"[OK] SMS sent command for: {number}")

    def play_music(self, song_name: str):
        """Deep link se gaana chalao"""
        if not self.connected:
            return
            
        print(f"[Phone] Searching for song: {song_name}")
        
        # Spotify search intent
        url = f"spotify:search:{song_name.replace(' ', '%20')}"
        
        # Try Spotify first
        output = self._run_adb([
            "shell", "am", "start", "-a", "android.intent.action.VIEW", "-d", url
        ])
        
        # Fallback to YouTube Music if Spotify fails
        if "error" in output.lower():
            yt_url = f"https://music.youtube.com/search?q={song_name.replace(' ', '+')}"
            self._run_adb([
                "shell", "am", "start", "-a", "android.intent.action.VIEW", "-d", yt_url
            ])
            
        print(f"[OK] Music search command sent for: {song_name}")

    def type_long_text(self, text: str):
        """Typing long code or text with newlines"""
        if not self.connected:
            return
            
        print(f"[Phone] Typing content ({len(text)} chars)...")
        lines = text.split("\n")
        for line in lines:
            if line.strip():
                # Escape for ADB
                safe_line = line.replace(" ", "%s").replace("'", "\\'").replace("(", "\\(").replace(")", "\\)")
                self._run_adb(["shell", "input", "text", safe_line])
            self._run_adb(["shell", "input", "keyevent", "66"]) # Enter/Newline
            time.sleep(0.1)

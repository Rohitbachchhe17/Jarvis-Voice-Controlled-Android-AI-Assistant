"""
Command Router - Voice command ko samajhkar sahi handler ko bhejta hai
Supports: Hinglish (Hindi + English mixed) commands
"""

import webbrowser
import datetime
import os
import subprocess
import time


class CommandRouter:
    def __init__(self, jarvis):
        self.jarvis = jarvis
        
        # ─── COMMAND KEYWORDS MAP ─────────────────────
        self.commands = {
            # Phone Commands
            "call":         self._handle_call,
            "call karo":    self._handle_call,
            "call lagao":   self._handle_call,
            "phone karo":   self._handle_call,
            
            # WhatsApp
            "whatsapp":     self._handle_whatsapp,
            "send message": self._handle_whatsapp,
            "message":      self._handle_whatsapp,
            
            # Code Writing
            "write code":   self._handle_write_code,
            "code for":     self._handle_write_code,
            "create code":  self._handle_write_code,
            
            # SMS / Text Messages
            "send text":    self._handle_sms,
            "text message": self._handle_sms,
            "sms":          self._handle_sms,
            "send sms":     self._handle_sms,
            
            # Apps Open Karna
            "open":         self._handle_open_app,
            "launch":       self._handle_open_app,
            
            # Website
            "website":      self._handle_website,
            "search karo":  self._handle_search,
            "dhundho":      self._handle_search,
            "google":       self._handle_search,
            
            # YouTube
            "youtube":      self._handle_youtube,
            "video":        self._handle_youtube,
            
            # Music
            "play music":   self._handle_music,
            "play song":    self._handle_music,
            "song":         self._handle_music,
            "music":        self._handle_music,
            
            # Time / Date
            "time":         self._handle_time,
            "samay":        self._handle_time,
            "kitne baje":   self._handle_time,
            "date":         self._handle_date,
            "aaj ka din":   self._handle_date,
            "kal":          self._handle_date,
            
            # Screenshot
            "screenshot":   self._handle_screenshot,
            "photo le":     self._handle_screenshot,
            
            # Volume
            "volume":       self._handle_volume,
            "awaaz":        self._handle_volume,
            
            # Battery
            "battery":      self._handle_battery,
            "charge":       self._handle_battery,
            
            # Notifications
            "notification": self._handle_notifications,
            
            # Stop
            "band karo":    self._stop_jarvis,
            "ruko":         self._stop_jarvis,
            "bye":          self._stop_jarvis,
            "exit":         self._stop_jarvis,
        }

    # ─── ROUTE ───────────────────────────────────────
    def route(self, command: str) -> bool:
        command = command.lower().strip()
        
        for keyword, handler in self.commands.items():
            if keyword in command:
                handler(command)
                return True
        
        return False  # Koi command match nahi hua

    # ─── HANDLERS ────────────────────────────────────

    def _handle_call(self, command: str):
        """Contact ka naam nikaalo aur call lagao"""
        name = self._extract_after_keywords(
            command, ["call to", "dial", "call", "phone to"]
        )
        
        if not name:
            self.jarvis.speak("Whom should I call, Sir?")
            name = self.jarvis.listen()
            if not name: return

        self.jarvis.speak(f"Calling {name}, Sir.")
        self.jarvis.android.make_call(name)

    def _handle_whatsapp(self, command: str):
        """WhatsApp pe message ya open karo"""
        name = self._extract_after_keywords(
            command, ["send message to", "message to", "whatsapp to", "whatsapp"]
        )
        
        # Agar naam nahi mila, pucho
        if not name:
            self.jarvis.speak("To whom should I send the message, Sir?")
            name = self.jarvis.listen()
            if not name: return

        self.jarvis.speak(f"What is the message for {name}, Sir?")
        message = self.jarvis.listen()
        
        if message:
            self.jarvis.speak(f"Sending message to {name}, Sir.")
            self.jarvis.android.open_whatsapp(name, message)
        else:
            self.jarvis.speak("Opening WhatsApp, Sir.")
            self.jarvis.android.open_app("com.whatsapp")

    def _handle_write_code(self, command: str):
        """AI se code likhwao aur mobile notepad pe type karo"""
        topic = self._extract_after_keywords(
            command, ["write code for", "code for", "create code for", "write code"]
        )
        
        if not topic:
            self.jarvis.speak("What code should I write, Sir?")
            topic = self.jarvis.listen()
            if not topic: return

        self.jarvis.speak(f"Generating code for {topic}. Please wait, Sir.")
        
        # AI se code mango (Prompt updated to only give code)
        prompt = f"Write a clean and simple code for {topic}. Only provide the code, no explanation."
        code = self.jarvis.brain.ask(prompt)
        
        self.jarvis.speak("Opening Notepad on your phone, Sir.")
        self.jarvis.android.open_app_by_name("notes")
        
        # Thoda wait karo app khulne ke liye
        import time
        time.sleep(3)
        
        # New note create karne ke liye '+' button (Xioami notes common position)
        # self.jarvis.android._run_adb(["shell", "input", "tap", "900", "2100"]) 
        # time.sleep(1)
        
        self.jarvis.speak("Typing the code now, Sir.")
        self.jarvis.android.type_long_text(code)
        self.jarvis.speak("Code has been written to your phone, Sir.")

    def _handle_sms(self, command: str):
        """SMS bhejne ka conversational handler"""
        name = self._extract_after_keywords(
            command, ["send sms to", "send text to", "message to", "sms to", "text to"]
        )
        
        if not name:
            self.jarvis.speak("To whom should I send the text message, Sir?")
            name = self.jarvis.listen()
            if not name: return

        self.jarvis.speak(f"What should I write in the message for {name}, Sir?")
        message = self.jarvis.listen()
        
        if message:
            self.jarvis.speak(f"Sending text message to {name}, Sir.")
            self.jarvis.android.send_sms(name, message)
        else:
            self.jarvis.speak("Opening messages, Sir.")
            self.jarvis.android.open_app("com.google.android.apps.messaging")

    def _handle_open_app(self, command: str):
        """Koi bhi app phone pe kholo"""
        app_name = self._extract_after_keywords(
            command, ["kholo", "open karo", "open", "chalu karo"]
        )
        if app_name:
            self.jarvis.speak(f"{app_name} khol raha hoon sir.")
            self.jarvis.android.open_app_by_name(app_name)
        else:
            self.jarvis.speak("Kaunsa app kholun sir?")

    def _handle_website(self, command: str):
        """Website kholo"""
        site = self._extract_after_keywords(command, ["website", "site"])
        if site:
            if "." not in site:
                site = site.replace(" ", "") + ".com"
            url = f"https://{site}"
            self.jarvis.speak(f"{site} khol raha hoon sir.")
            webbrowser.open(url)
        else:
            self.jarvis.speak("Kaunsi website kholun sir?")

    def _handle_search(self, command: str):
        """Google pe search karo"""
        query = self._extract_after_keywords(
            command, ["search karo", "dhundho", "google pe", "google"]
        )
        if query:
            self.jarvis.speak(f"{query} search kar raha hoon sir.")
            url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            webbrowser.open(url)
        else:
            self.jarvis.speak("Kya search karun sir?")

    def _handle_youtube(self, command: str):
        """YouTube pe video search karo"""
        query = self._extract_after_keywords(
            command, ["youtube pe", "youtube par", "youtube", "video"]
        )
        if query:
            self.jarvis.speak(f"YouTube pe {query} search kar raha hoon sir.")
            url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
            webbrowser.open(url)
        else:
            self.jarvis.speak("YouTube khol raha hoon sir.")
            webbrowser.open("https://www.youtube.com")

    def _handle_music(self, command: str):
        """Gaana search karke chalao"""
        song = self._extract_after_keywords(
            command, ["play music", "play song", "song", "music", "search song"]
        )
        
        if not song:
            self.jarvis.speak("Which song would you like to hear, Sir?")
            song = self.jarvis.listen()
            if not song: return

        self.jarvis.speak(f"Playing {song} for you, Sir. Enjoy!")
        self.jarvis.android.play_music(song)

    def _handle_time(self, command: str):
        """Current time batao"""
        now = datetime.datetime.now()
        hour = now.strftime("%I")
        minute = now.strftime("%M")
        period = "baje subah" if now.hour < 12 else ("baje dopahar" if now.hour < 17 else "baje shaam")
        self.jarvis.speak(f"Sir, abhi {hour} bajkar {minute} minute hain.")

    def _handle_date(self, command: str):
        """Aaj ki date batao"""
        now = datetime.datetime.now()
        days = ["Somwar", "Mangalwar", "Budhwar", "Guruwar", "Shukrawar", "Shanaiwar", "Raviwar"]
        months = ["January", "February", "March", "April", "May", "June", 
                  "July", "August", "September", "October", "November", "December"]
        day_name = days[now.weekday()]
        month_name = months[now.month - 1]
        self.jarvis.speak(f"Aaj {day_name} hai, {now.day} {month_name} {now.year}.")

    def _handle_screenshot(self, command: str):
        """Android screenshot lo"""
        self.jarvis.speak("Screenshot le raha hoon sir.")
        self.jarvis.android.take_screenshot()

    def _handle_volume(self, command: str):
        """Volume control"""
        if "badhao" in command or "zyada" in command or "up" in command:
            self.jarvis.android.adjust_volume("up")
            self.jarvis.speak("Volume badha diya sir.")
        elif "kam karo" in command or "down" in command or "kam" in command:
            self.jarvis.android.adjust_volume("down")
            self.jarvis.speak("Volume kam kar diya sir.")
        elif "mute" in command or "band" in command:
            self.jarvis.android.adjust_volume("mute")
            self.jarvis.speak("Phone mute kar diya sir.")
        else:
            self.jarvis.speak("Volume badhana hai ya kam karna hai sir?")

    def _handle_battery(self, command: str):
        """Battery status"""
        level = self.jarvis.android.get_battery()
        if level:
            self.jarvis.speak(f"Sir, battery {level} percent hai.")
        else:
            self.jarvis.speak("Battery status nahi mil paaya sir.")

    def _handle_notifications(self, command: str):
        """Notifications dikhao"""
        self.jarvis.speak("Notifications dikha raha hoon sir.")
        self.jarvis.android.show_notifications()

    def _stop_jarvis(self, command: str):
        """Jarvis band karo"""
        self.jarvis.stop()

    # ─── UTILITY ─────────────────────────────────────
    def _extract_after_keywords(self, command: str, keywords: list) -> str:
        """Command mein se keyword ke baad ka text nikaalo"""
        for kw in sorted(keywords, key=len, reverse=True):  # Longest first
            if kw in command:
                after = command.split(kw, 1)[-1].strip()
                # Common filler words hatao
                for filler in ["ko", "ki", "ka", "se", "pe", "par", "please", "sir", "bhai"]:
                    after = after.replace(f" {filler} ", " ").strip()
                    if after.startswith(filler + " "):
                        after = after[len(filler):].strip()
                return after
        return ""

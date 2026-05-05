"""
+------------------------------------------+
|         JARVIS - Main Controller         |
|   Voice AI Assistant for Android Control |
+------------------------------------------+
"""

import speech_recognition as sr
import pyttsx3
import threading
import time
import datetime
import webbrowser
import subprocess
import sys
import os
from core.command_router import CommandRouter
from core.ai_brain import AIBrain
from phone.android_controller import AndroidController

class Jarvis:
    def __init__(self):
        print("\n[AI] JARVIS Initializing...")
        
        # Text-to-Speech Engine
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 170)
        self.engine.setProperty('volume', 1.0)
        
        # English voice set karo
        voices = self.engine.getProperty('voices')
        for voice in voices:
            if 'english' in voice.name.lower() or 'zira' in voice.name.lower() or 'david' in voice.name.lower():
                self.engine.setProperty('voice', voice.id)
                break
        
        # Speech Recognizer
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 300
        self.recognizer.dynamic_energy_threshold = True
        self.microphone = sr.Microphone()
        
        # Sub-modules
        self.router = CommandRouter(self)
        self.brain = AIBrain()
        self.android = AndroidController()
        
        # State
        self.is_listening = False
        self.wake_word = "jarvis"
        self.running = True
        
        print("[OK] JARVIS Ready!\n")
        self.speak("Hello Sir, I am Jarvis. How can I help you today?")

    # ─── SPEAK ───────────────────────────────────────
    def speak(self, text):
        print(f"\n[AI] JARVIS: {text}")
        self.engine.say(text)
        self.engine.runAndWait()

    # ─── LISTEN ──────────────────────────────────────
    def listen(self):
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            print("\n[Listening] Sun raha hoon...")
            try:
                audio = self.recognizer.listen(source, timeout=8, phrase_time_limit=10)
                text = self.recognizer.recognize_google(
                    audio, 
                    language="en-IN"   # English (India)
                )
                print(f"[User] Aapne bola: {text}")
                return text.lower()
            except sr.WaitTimeoutError:
                return None
            except sr.UnknownValueError:
                return None
            except sr.RequestError:
                self.speak("Internet connection check karein sir.")
                return None

    # ─── WAKE WORD DETECTION ─────────────────────────
    def wait_for_wake_word(self):
        print(f"\n[Standby] Wake word ka intezaar hai: '{self.wake_word}'")
        while self.running:
            command = self.listen()
            if command and self.wake_word in command:
                self.speak("Yes Sir?")
                return True
        return False

    # ─── PROCESS COMMAND ─────────────────────────────
    def process_command(self, command):
        if not command:
            return
        
        # Route command to appropriate handler
        handled = self.router.route(command)
        
        # Agar koi specific command nahi mila, AI se poochho
        if not handled:
            response = self.brain.ask(command)
            self.speak(response)

    # ─── MAIN LOOP ───────────────────────────────────
    def run(self):
        self.speak("Jarvis active hai sir. Mujhe 'Jarvis' bolkar bulaein.")
        
        while self.running:
            # Wake word suno
            if self.wait_for_wake_word():
                # Command suno
                command = self.listen()
                if command:
                    self.process_command(command)
                else:
                    self.speak("Kuch nahi suna sir, dobara bolein.")

    def stop(self):
        self.running = False
        self.speak("Theek hai sir, main band ho raha hoon. Khuda hafiz!")
        sys.exit(0)


# ─── ENTRY POINT ─────────────────────────────────────
if __name__ == "__main__":
    jarvis = Jarvis()
    try:
        jarvis.run()
    except KeyboardInterrupt:
        jarvis.stop()

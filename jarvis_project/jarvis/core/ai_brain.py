"""
AI Brain - General questions ke liye intelligent responses
Uses: Google Gemini API (free) ya OpenAI
"""

import os
import json
try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False

try:
    import openai
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False


class AIBrain:
    def __init__(self):
        # ⚠️ APNA API KEY YAHAN DAALEIN
        self.gemini_key = os.getenv("GEMINI_API_KEY", "YOUR_GEMINI_API_KEY_HERE")
        self.openai_key = os.getenv("OPENAI_API_KEY", "")
        self.openrouter_key = os.getenv("OPENROUTER_API_KEY", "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")
        
        self.model = "gpt-4o-mini" # OpenRouter model
        self.setup()

    def setup(self):
        """AI model setup karo"""
        # OpenRouter Check (Priority)
        if self.openrouter_key and self.openrouter_key != "YOUR_OPENROUTER_KEY_HERE":
            self.provider = "openrouter"
            print("[OK] AI Brain: OpenRouter connected (Model: gpt-4o-mini)")
            return

        if GEMINI_AVAILABLE and self.gemini_key != "YOUR_GEMINI_API_KEY_HERE":
            try:
                genai.configure(api_key=self.gemini_key)
                self.model = genai.GenerativeModel('gemini-pro')
                self.provider = "gemini"
                print("[OK] AI Brain: Google Gemini connected")
                return
            except Exception as e:
                print(f"[WARN] Gemini error: {e}")
        
        if OPENAI_AVAILABLE and self.openai_key:
            try:
                openai.api_key = self.openai_key
                self.provider = "openai"
                print("[OK] AI Brain: OpenAI connected")
                return
            except Exception as e:
                print(f"[WARN] OpenAI error: {e}")
        
        # Fallback - Offline mode
        self.provider = "offline"
        print("[INFO] AI Brain: Offline mode (API key nahi mili)")

    def ask(self, question: str) -> str:
        """Question poochho, answer lo"""
        
        system_prompt = """
        You are Jarvis - a highly intelligent and helpful AI assistant.
        Rules:
        1. Respond in clear English.
        2. Keep answers short and professional (2-3 sentences max).
        3. Address the user as "Sir".
        4. Be helpful, friendly, and efficient.
        """
        
        if self.provider == "openrouter":
            return self._ask_openrouter(question, system_prompt)
        elif self.provider == "gemini" and self.model:
            return self._ask_gemini(question, system_prompt)
        elif self.provider == "openai":
            return self._ask_openai(question, system_prompt)
        else:
            return self._offline_response(question)

    def _ask_openrouter(self, question: str, system: str) -> str:
        try:
            import requests
            url = "https://openrouter.ai/api/v1/chat/completions"
            headers = {
                "Authorization": f"Bearer {self.openrouter_key}",
                "Content-Type": "application/json",
                "HTTP-Referer": "https://github.com/OpenRouterTeam/openrouter-python", # Optional
                "X-Title": "Jarvis AI Assistant" # Optional
            }
            data = {
                "model": "openai/gpt-4o-mini",
                "messages": [
                    {"role": "system", "content": system},
                    {"role": "user", "content": question}
                ]
            }
            response = requests.post(url, headers=headers, json=data)
            response.raise_for_status()
            result = response.json()
            return result['choices'][0]['message']['content'].strip()
        except Exception as e:
            return f"Sir, OpenRouter se connection nahi ho pa raha. Error: {str(e)[:50]}"

    def _ask_gemini(self, question: str, system: str) -> str:
        try:
            prompt = f"{system}\n\nUser: {question}\nJarvis:"
            response = self.model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            return f"Sir, abhi AI se connect nahi ho pa raha. Error: {str(e)[:50]}"

    def _ask_openai(self, question: str, system: str) -> str:
        try:
            # Note: Compatibility check for older/newer OpenAI versions
            if hasattr(openai, 'ChatCompletion'):
                response = openai.ChatCompletion.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": system},
                        {"role": "user", "content": question}
                    ],
                    max_tokens=150
                )
                return response.choices[0].message.content.strip()
            else:
                # Newer OpenAI v1.0.0+ syntax
                from openai import OpenAI
                client = OpenAI(api_key=self.openai_key)
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": system},
                        {"role": "user", "content": question}
                    ],
                    max_tokens=150
                )
                return response.choices[0].message.content.strip()
        except Exception as e:
            return f"Sir, OpenAI se error aa gaya: {str(e)[:50]}"

    def _offline_response(self, question: str) -> str:
        """Basic offline responses"""
        q = question.lower()
        
        responses = {
            ("kaisa", "how are"): "Main bilkul theek hoon sir, aapki seva mein haazir hoon!",
            ("naam", "name", "kaun"): "Main Jarvis hoon sir, aapka personal AI assistant!",
            ("shukriya", "thanks", "thank"): "Hamesha sir! Koi aur kaam ho toh batayein.",
            ("mausam", "weather"): "Sir, weather ke liye internet chahiye. Seedha Google pe search karein.",
            ("joke", "mazak"): "Sir, ek joke: Software developer restaurant mein gaya. Waiter ne kaha 'Table for 1?' Developer bola 'Nahi, for undefined!'",
        }
        
        for keywords, response in responses.items():
            if any(kw in q for kw in keywords):
                return response
        
        return (
            "Sir, main samjha nahi. "
            "Behtar jawab ke liye OpenRouter ya Gemini API key set karein. "
            "Abhi main limited mode mein hoon."
        )

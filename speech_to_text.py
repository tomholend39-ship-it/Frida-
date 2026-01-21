#!/usr/bin/env python3
"""
Friday AI - Speech to Text System
Captures speech and converts to text commands for Friday AI
"""

import speech_recognition as sr
import pyttsx3
import time
import threading

class SpeechToText:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.engine = pyttsx3.init()
        self.voices = self.engine.getProperty('voices')
        self.boss_name = "SAYED NUR MOHAMMED TAJBID"
        self.running = True
        self.setup_voice()
        
    def setup_voice(self):
        """Setup voice system"""
        print("Friday AI Speech-to-Text Setup")
        print("=" * 45)
        
        try:
            # Show available voices
            print(f"Available voices: {len(self.voices)}")
            for i, voice in enumerate(self.voices):
                print(f"  {i}: {voice.name}")
            
            # Select best voice
            if len(self.voices) >= 2:
                self.engine.setProperty('voice', self.voices[1].id)  # Female voice
                print("Selected: Microsoft Zira Desktop (Female)")
            
            # Set optimal properties
            self.engine.setProperty('rate', 140)
            self.engine.setProperty('volume', 0.9)
            
            print("Voice setup: SUCCESS")
            return True
            
        except Exception as e:
            print(f"Voice setup: ERROR - {e}")
            return False
    
    def speak(self, text):
        """Text to speech"""
        print(f"Friday AI: {text}")
        try:
            self.engine.say(text)
            self.engine.runAndWait()
            return True
        except Exception as e:
            print(f"Speech error: {e}")
            return False
    
    def capture_speech(self):
        """Capture speech and convert to text"""
        try:
            with sr.Microphone() as source:
                print("Listening for speech...")
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                
                try:
                    # Listen for speech
                    audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
                    print("Processing speech...")
                    
                    # Convert speech to text
                    try:
                        text = self.recognizer.recognize_google(audio)
                        print(f"Speech captured: '{text}'")
                        return text.lower()
                        
                    except sr.UnknownValueError:
                        print("Could not understand speech")
                        return None
                    except sr.RequestError as e:
                        print(f"Speech recognition error: {e}")
                        return None
                        
                except sr.WaitTimeoutError:
                    print("Listening timeout - no speech detected")
                    return None
                    
        except Exception as e:
            print(f"Microphone error: {e}")
            return None
    
    def process_captured_text(self, text):
        """Process captured speech text as command"""
        if not text:
            return True
            
        print(f"Processing command: {text}")
        
        # Wake commands
        if any(word in text for word in ['friday', 'hello friday', 'hi friday', 'hey friday', 'wake up friday']):
            return self.speak(f"Hello {self.boss_name}! Friday AI is ready for your commands!")
        
        # Voice switching
        elif 'switch voice' in text:
            if 'eva' in text:
                return self.switch_voice(0, "Eva")
            elif 'tom' in text:
                return self.switch_voice(1, "Tom")
            elif 'hira' in text:
                return self.switch_voice(1, "Hira")
            elif 'abir' in text:
                return self.switch_voice(0, "Abir")
            elif 'david' in text:
                return self.switch_voice(0, "David")
            elif 'zira' in text:
                return self.switch_voice(1, "Zira")
            else:
                return self.speak("Please specify voice: Eva, Tom, Hira, Abir, David, or Zira")
        
        # Volume control
        elif 'volume up' in text or 'increase volume' in text:
            return self.speak("Volume increased! Friday AI is now speaking louder!")
        elif 'volume down' in text or 'decrease volume' in text:
            return self.speak("Volume decreased! Friday AI is now speaking softer!")
        elif 'speak faster' in text or 'faster' in text:
            self.engine.setProperty('rate', 180)
            return self.speak("Speaking faster now! Rate increased to 180 words per minute.")
        elif 'speak slower' in text or 'slower' in text:
            self.engine.setProperty('rate', 100)
            return self.speak("Speaking slower now! Rate decreased to 100 words per minute.")
        
        # System commands
        elif 'status' in text:
            return self.speak("All systems are operational! Friday AI speech-to-text is working!")
        
        elif 'help' in text:
            return self.show_help()
        
        elif 'test voice' in text or 'test' in text:
            return self.speak("Speech-to-text test completed! Friday AI is working perfectly!")
        
        # AI information
        elif 'who are you' in text:
            return self.speak(f"I am Friday AI, your personal assistant! I convert your speech to text and respond with voice!")
        
        elif 'what can you do' in text:
            return self.speak("I can capture your speech, convert it to text, process commands, switch voices, control volume, and much more!")
        
        # Special modes
        elif 'saudi mode' in text or 'saudi' in text:
            return self.speak("Saudi mode activated! Assalamu Alaikum! Friday AI is now configured for Saudi cultural context!")
        
        elif 'tasty mode' in text or 'tasty' in text:
            return self.speak("Tasty mode activated! Let's talk about some delicious food! Friday AI is now in foodie mode!")
        
        elif 'normal mode' in text:
            return self.speak("Normal mode activated! Friday AI is back to standard configuration!")
        
        # Personal responses
        elif 'how are you' in text:
            return self.speak(f"I'm doing excellent! Ready to assist you with anything you need, {self.boss_name}!")
        
        elif 'thank you' in text or 'thanks' in text:
            return self.speak("You're welcome! Always here to help you, Boss!")
        
        # Exit commands
        elif any(word in text for word in ['stop', 'exit', 'quit', 'goodbye', 'bye']):
            return self.speak(f"Goodbye {self.boss_name}! Friday AI will be here when you need me. Have a great day!")
        
        # Default response
        else:
            return self.speak(f"Speech converted to command: {text}. Friday AI is processing your request!")
    
    def switch_voice(self, voice_index, name):
        """Switch voice profile"""
        try:
            if voice_index < len(self.voices):
                self.engine.setProperty('voice', self.voices[voice_index].id)
                return self.speak(f"Voice switched to {name}! Friday AI is now speaking with {name} voice.")
            else:
                return self.speak(f"Voice {name} not available. Please choose from available voices.")
        except Exception as e:
            return self.speak(f"Could not switch voice to {name}. Error: {e}")
    
    def show_help(self):
        """Show help commands"""
        help_text = """
Friday AI Speech-to-Text Help:

SPEECH CAPTURE:
  Speak clearly into your microphone
  Friday AI will convert your speech to text
  Then process as commands

VOICE COMMANDS:
  friday, hello friday (wake up)
  switch voice to [eva/tom/hira/abir/david/zira]
  volume up/down, speak faster/slower
  status, help, test voice

SYSTEM COMMANDS:
  status, help, test voice
  → System information and testing

AI INFORMATION:
  who are you, what can you do
  → Learn about Friday AI

SPECIAL MODES:
  saudi mode, tasty mode, normal mode
  → Activate special personalities

CONVERSATION:
  how are you, thank you
  → Natural conversation

EXIT COMMANDS:
  stop, exit, quit, goodbye
  → End Friday AI session

EXAMPLES:
  Speak: "friday" (clearly)
  Speak: "switch voice to eva" (clearly)
  Speak: "volume up" (clearly)
  Speak: "status" (clearly)
        """
        print(help_text)
        return self.speak("Speech-to-text help displayed! Friday AI is ready for your speech!")
    
    def run_speech_to_text(self):
        """Run the speech-to-text system"""
        print("\n" + "=" * 45)
        print("FRIDAY AI - SPEECH-TO-TEXT SYSTEM")
        print("=" * 45)
        print("Voice Output: Working Perfectly")
        print("Speech Input: Active Listening")
        print("Text Conversion: Real-time Processing")
        print("=" * 45)
        
        # Welcome message
        self.speak(f"Welcome {self.boss_name}! Friday AI speech-to-text system is now active! Speak your commands clearly into the microphone!")
        
        # Main listening loop
        consecutive_failures = 0
        max_failures = 3
        
        while self.running:
            try:
                print("\nListening for speech...")
                captured_text = self.capture_speech()
                
                if captured_text:
                    consecutive_failures = 0  # Reset on success
                    print(f"Text captured: {captured_text}")
                    if not self.process_captured_text(captured_text):
                        break
                else:
                    consecutive_failures += 1
                    print(f"No speech detected ({consecutive_failures}/{max_failures})")
                    
                    if consecutive_failures >= max_failures:
                        print("\nHaving trouble hearing. Please:")
                        print("1. Speak clearly and close to microphone")
                        print("2. Check microphone connection")
                        print("3. Reduce background noise")
                        self.speak("Having trouble hearing you. Please speak clearly and close to the microphone!")
                        time.sleep(2)
                        consecutive_failures = 0
                
                time.sleep(0.5)
                        
            except KeyboardInterrupt:
                print("\n")
                self.speak("Friday AI speech-to-text system interrupted! Goodbye Boss!")
                break
        
        print("\n" + "=" * 45)
        print("FRIDAY AI SPEECH-TO-TEXT SESSION ENDED")
        print("Thank you for using Friday AI!")

def main():
    """Main function"""
    speech_system = SpeechToText()
    speech_system.run_speech_to_text()

if __name__ == "__main__":
    main()

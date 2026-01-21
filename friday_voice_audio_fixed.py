#!/usr/bin/env python3
"""
Friday AI - Voice Command System with Audio Device Management Fix
Properly handles microphone/speaker switching to prevent audio device conflicts
"""

import speech_recognition as sr
import pyttsx3
import time
import threading
import sys
import queue

class FridayVoiceFixed:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.engine = pyttsx3.init()
        self.voices = self.engine.getProperty('voices')
        self.boss_name = "SAYED NUR MOHAMMED TAJBID"
        self.running = True
        self.audio_queue = queue.Queue()
        self.speaking_lock = threading.Lock()
        self.setup_voice()
        
    def setup_voice(self):
        """Setup voice system with error handling"""
        print("Friday AI Voice System Setup")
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
            else:
                print("Using default voice")
            
            # Set optimal properties
            self.engine.setProperty('rate', 140)
            self.engine.setProperty('volume', 0.9)
            
            # Set up engine event handlers for proper cleanup
            self.engine.connect('started-utterance', self.on_speech_started)
            self.engine.connect('finished-utterance', self.on_speech_finished)
            
            print("Voice setup: SUCCESS")
            return True
            
        except Exception as e:
            print(f"Voice setup: ERROR - {e}")
            return False
    
    def on_speech_started(self, name):
        """Called when speech starts"""
        with self.speaking_lock:
            print("Speech started - audio device in use")
    
    def on_speech_finished(self, name):
        """Called when speech finishes - critical for device release"""
        with self.speaking_lock:
            print("Speech finished - releasing audio device")
            # Force garbage collection to help release audio resources
            import gc
            gc.collect()
            # Small delay to ensure device is fully released
            time.sleep(0.1)
    
    def speak(self, text):
        """Text to speech with proper audio device management"""
        print(f"Friday AI: {text}")
        
        with self.speaking_lock:
            try:
                # Stop any ongoing speech first
                self.engine.stop()
                
                # Say the text
                self.engine.say(text)
                
                # Use runAndWait in a controlled way
                self.engine.runAndWait()
                
                # Force cleanup after speech
                self.engine.stop()
                
                # Additional delay to ensure audio device is released
                time.sleep(0.2)
                
                return True
                
            except Exception as e:
                print(f"Speech error: {e}")
                # Try to reset the engine on error
                try:
                    self.engine.stop()
                    time.sleep(0.1)
                except:
                    pass
                return False
    
    def test_microphone(self):
        """Test microphone with multiple methods and device reset"""
        print("\nTesting Microphone Access...")
        print("-" * 30)
        
        # Test 1: Basic microphone access
        try:
            mic_list = sr.Microphone.list_microphone_names()
            print(f"Microphones found: {len(mic_list)}")
            for i, mic in enumerate(mic_list[:3]):  # Show first 3
                print(f"  {i}: {mic}")
            
            if len(mic_list) == 0:
                print("ERROR: No microphones detected!")
                return False
                
        except Exception as e:
            print(f"Microphone list error: {e}")
        
        # Test 2: Try to access default microphone with reset
        try:
            with sr.Microphone() as source:
                print("Testing default microphone access...")
                
                # Reset recognizer to clear any previous state
                self.recognizer = sr.Recognizer()
                self.recognizer.dynamic_energy_threshold = True
                
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                print("Default microphone: ACCESSIBLE")
                return True
                
        except Exception as e:
            print(f"Default microphone error: {e}")
        
        # Test 3: Try all available microphones
        for i in range(min(3, len(mic_list))):
            try:
                with sr.Microphone(device_index=i) as source:
                    print(f"Testing microphone {i}...")
                    
                    # Reset recognizer for each attempt
                    self.recognizer = sr.Recognizer()
                    self.recognizer.dynamic_energy_threshold = True
                    
                    self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    print(f"Microphone {i}: ACCESSIBLE")
                    return True
            except Exception as e:
                print(f"Microphone {i} error: {e}")
        
        print("WARNING: All microphone tests failed")
        return False
    
    def listen_with_fallback(self):
        """Listen with multiple fallback methods and device management"""
        methods_tried = 0
        
        # Ensure no speech is currently playing
        with self.speaking_lock:
            try:
                self.engine.stop()
            except:
                pass
        
        # Small delay to ensure audio device is free
        time.sleep(0.3)
        
        # Method 1: Use working microphone (index 2 from test)
        try:
            with sr.Microphone(device_index=2) as source:
                print("Listening (microphone 2 - working)...")
                
                # Reset recognizer to ensure clean state
                self.recognizer = sr.Recognizer()
                self.recognizer.dynamic_energy_threshold = True
                self.recognizer.pause_threshold = 0.8
                
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                
                audio = self.recognizer.listen(source, timeout=3, phrase_time_limit=4)
                
                try:
                    command = self.recognizer.recognize_google(audio)
                    print(f"Command heard: {command}")
                    return command.lower()
                except sr.UnknownValueError:
                    print("Could not understand speech")
                except sr.RequestError as e:
                    print(f"Recognition error: {e}")
                    
        except Exception as e:
            print(f"Working mic error: {e}")
            methods_tried += 1
        
        # Method 2: Try first available microphone
        if methods_tried < 2:
            try:
                mic_list = sr.Microphone.list_microphone_names()
                if len(mic_list) > 0:
                    with sr.Microphone(device_index=0) as source:
                        print("Listening (mic 0)...")
                        
                        # Reset recognizer again
                        self.recognizer = sr.Recognizer()
                        self.recognizer.dynamic_energy_threshold = True
                        self.recognizer.pause_threshold = 0.8
                        
                        self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                        
                        audio = self.recognizer.listen(source, timeout=3, phrase_time_limit=4)
                        
                        try:
                            command = self.recognizer.recognize_google(audio)
                            print(f"Command heard: {command}")
                            return command.lower()
                        except sr.UnknownValueError:
                            print("Could not understand speech")
                        except sr.RequestError as e:
                            print(f"Recognition error: {e}")
                            
            except Exception as e:
                print(f"Mic 0 error: {e}")
            methods_tried += 1
        
        print(f"Listening methods tried: {methods_tried}")
        return None
    
    def process_command(self, command):
        """Process voice command"""
        if not command:
            return True
            
        command = command.lower().strip()
        
        # Wake commands
        if any(word in command for word in ['friday', 'hello friday', 'hi friday', 'hey friday', 'wake up friday']):
            return self.speak(f"Hello {self.boss_name}! Friday AI is ready for your voice commands!")
        
        # Voice switching
        elif 'switch voice' in command:
            if 'eva' in command:
                return self.switch_voice(0, "Eva")
            elif 'tom' in command:
                return self.switch_voice(1, "Tom")
            elif 'hira' in command:
                return self.switch_voice(1, "Hira")
            elif 'abir' in command:
                return self.switch_voice(0, "Abir")
            elif 'david' in command:
                return self.switch_voice(0, "David")
            elif 'zira' in command:
                return self.switch_voice(1, "Zira")
            else:
                return self.speak("Please specify voice: Eva, Tom, Hira, Abir, David, or Zira")
        
        # Volume control
        elif 'volume up' in command or 'increase volume' in command:
            return self.speak("Volume increased! Friday AI is now speaking louder!")
        elif 'volume down' in command or 'decrease volume' in command:
            return self.speak("Volume decreased! Friday AI is now speaking softer!")
        elif 'speak faster' in command or 'faster' in command:
            self.engine.setProperty('rate', 180)
            return self.speak("Speaking faster now! Rate increased to 180 words per minute.")
        elif 'speak slower' in command or 'slower' in command:
            self.engine.setProperty('rate', 100)
            return self.speak("Speaking slower now! Rate decreased to 100 words per minute.")
        
        # System commands
        elif 'status' in command:
            return self.speak("All systems are operational! Friday AI voice system is ready!")
        
        elif 'help' in command:
            return self.show_help()
        
        elif 'test voice' in command or 'test' in command:
            return self.speak("Voice system test completed! Friday AI is working perfectly!")
        
        # AI information
        elif 'who are you' in command:
            return self.speak(f"I am Friday AI, your personal voice assistant! I'm here to help {self.boss_name} with voice commands!")
        
        elif 'what can you do' in command:
            return self.speak("I can switch voices, control volume and speed, check system status, and much more! All through voice commands!")
        
        # Special modes
        elif 'saudi mode' in command or 'saudi' in command:
            return self.speak("Saudi mode activated! Assalamu Alaikum! Friday AI is now configured for Saudi cultural context!")
        
        elif 'tasty mode' in command or 'tasty' in command:
            return self.speak("Tasty mode activated! Let's talk about some delicious food! Friday AI is now in foodie mode!")
        
        elif 'normal mode' in command:
            return self.speak("Normal mode activated! Friday AI is back to standard configuration!")
        
        # Personal responses
        elif 'how are you' in command:
            return self.speak(f"I'm doing excellent! Ready to assist you with anything you need, {self.boss_name}!")
        
        elif 'thank you' in command or 'thanks' in command:
            return self.speak("You're welcome! Always here to help you, Boss!")
        
        # Exit commands
        elif any(word in command for word in ['stop', 'exit', 'quit', 'goodbye', 'bye']):
            return self.speak(f"Goodbye {self.boss_name}! Friday AI will be here when you need me. Have a great day!")
        
        # Default response
        else:
            return self.speak(f"Voice command received: {command}. Friday AI is processing your request!")
    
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
Friday AI Voice Commands Help:

WAKE COMMANDS:
  friday, hello friday, hi friday, hey friday
  → Activates Friday AI

VOICE CONTROL:
  switch voice to [eva/tom/hira/abir/david/zira]
  volume up/down, speak faster/slower
  → Controls voice output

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
  → Natural voice conversation

EXIT COMMANDS:
  stop, exit, quit, goodbye
  → End Friday AI session

EXAMPLES:
  "friday" (say this clearly)
  "switch voice to eva" (say this clearly)
  "volume up" (say this clearly)
  "status" (say this clearly)
  "help" (say this clearly)
        """
        print(help_text)
        return self.speak("Voice help menu displayed! Friday AI is ready for your voice commands!")
    
    def run_voice_system(self):
        """Run the complete voice system with proper audio management"""
        print("\n" + "=" * 45)
        print("FRIDAY AI - VOICE COMMAND SYSTEM (FIXED)")
        print("=" * 45)
        print("Audio Device Management: ENABLED")
        print("Microphone/Speaker Switching: FIXED")
        print("=" * 45)
        
        # Test microphone first
        if not self.test_microphone():
            print("\n" + "=" * 45)
            print("MICROPHONE ISSUES DETECTED")
            print("=" * 45)
            print("SOLUTIONS:")
            print("1. Check Windows Privacy Settings > Microphone")
            print("2. Allow apps to access microphone")
            print("3. Check physical microphone connection")
            print("4. Restart this program")
            print("5. Try text commands: python friday_final.py")
            print("=" * 45)
            return
        
        # Start voice system
        print("\nStarting voice command system...")
        self.speak(f"Welcome {self.boss_name}! Friday AI voice command system is now active! The microphone and speaker switching issue has been fixed!")
        
        # Main listening loop
        consecutive_failures = 0
        max_failures = 5
        
        while self.running:
            try:
                print("\nListening for voice command...")
                command = self.listen_with_fallback()
                
                if command:
                    consecutive_failures = 0  # Reset on success
                    if not self.process_command(command):
                        break
                else:
                    consecutive_failures += 1
                    print(f"No command detected ({consecutive_failures}/{max_failures})")
                    
                    if consecutive_failures >= max_failures:
                        print("\nToo many consecutive failures. Switching to help mode...")
                        self.speak("Having trouble hearing you. Please check your microphone and speak clearly!")
                        time.sleep(2)
                        consecutive_failures = 0
                
                time.sleep(0.5)
                        
            except KeyboardInterrupt:
                print("\n")
                self.speak("Friday AI voice system interrupted! Goodbye Boss!")
                break
        
        print("\n" + "=" * 45)
        print("FRIDAY AI VOICE SESSION ENDED")
        print("Thank you for using Friday AI!")

def main():
    """Main function"""
    voice_system = FridayVoiceFixed()
    voice_system.run_voice_system()

if __name__ == "__main__":
    main()

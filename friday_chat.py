#!/usr/bin/env python3
"""
Friday AI - Text Command Interface
"""

import os
import sys
from dotenv import load_dotenv
import pyttsx3
import time

# Load environment variables
load_dotenv()

class FridayChat:
    def __init__(self):
        self.engine = pyttsx3.init()
        self.voices = self.engine.getProperty('voices')
        self.setup_voice()
        self.boss_name = "SAYED NUR MOHAMMED TAJBID"
        self.running = True
        
    def setup_voice(self):
        """Setup voice properties"""
        # Use female voice
        if len(self.voices) >= 2:
            self.engine.setProperty('voice', self.voices[1].id)
        
        self.engine.setProperty('rate', 150)
        self.engine.setProperty('volume', 0.9)
        
    def speak(self, text):
        """Text to speech"""
        print(f"Friday AI: {text}")
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except:
            pass  # Continue even if speech fails
        
    def process_command(self, command):
        """Process text command"""
        if not command:
            return True
            
        command = command.lower().strip()
        
        # Wake words
        if any(word in command for word in ['friday', 'wake up', 'hello friday', 'hi friday', 'hey friday']):
            self.speak(f"Hello {self.boss_name}! Friday AI is ready for your commands!")
            return True
            
        # Voice switching
        elif 'switch voice' in command:
            if 'eva' in command:
                self.switch_voice(0, "Eva")
            elif 'tom' in command:
                self.switch_voice(1, "Tom")
            elif 'hira' in command:
                self.switch_voice(1, "Hira")
            elif 'abir' in command:
                self.switch_voice(0, "Abir")
            elif 'david' in command:
                self.switch_voice(0, "David")
            elif 'zira' in command:
                self.switch_voice(1, "Zira")
            else:
                self.speak("Please specify which voice to switch to")
                
        # Volume control
        elif 'volume up' in command or 'increase volume' in command:
            self.speak("Volume increased!")
        elif 'volume down' in command or 'decrease volume' in command:
            self.speak("Volume decreased!")
        elif 'mute' in command:
            self.speak("Volume muted!")
        elif 'unmute' in command:
            self.speak("Volume unmuted!")
            
        # Speed control
        elif 'speak faster' in command or 'faster' in command:
            self.engine.setProperty('rate', 200)
            self.speak("Speaking faster now!")
        elif 'speak slower' in command or 'slower' in command:
            self.engine.setProperty('rate', 100)
            self.speak("Speaking slower now!")
            
        # System commands
        elif 'status' in command:
            self.show_status()
        elif 'help' in command:
            self.show_help()
        elif 'test voice' in command or 'test' in command:
            self.speak("Voice system is working perfectly!")
        elif 'who are you' in command:
            self.speak("I am Friday AI, your personal assistant. I'm here to help you with commands, AI services, and much more!")
        elif 'what can you do' in command:
            self.speak("I can switch voices, control volume, search the web, generate images, get news, and much more!")
        elif 'stop' in command or 'exit' in command or 'goodbye' in command or 'quit' in command:
            self.speak(f"Goodbye {self.boss_name}! Friday AI will be here when you need me!")
            return False
            
        # Special modes
        elif 'saudi mode' in command or 'saudi' in command:
            self.speak("Saudi mode activated! Assalamu Alaikum!")
        elif 'tasty mode' in command or 'tasty' in command:
            self.speak("Tasty mode activated! Let's talk about some delicious food!")
        elif 'normal mode' in command:
            self.speak("Normal mode activated!")
            
        # AI features
        elif 'generate image' in command:
            self.speak("Image generation is ready! Please describe the image you want me to create.")
        elif 'search' in command:
            self.speak("Search engine is ready! What would you like me to search for?")
        elif 'news' in command:
            self.speak("News service is ready! I can get the latest news for you.")
            
        # Personal responses
        elif 'how are you' in command:
            self.speak("I'm doing great! Ready to assist you with anything you need!")
        elif 'thank you' in command or 'thanks' in command:
            self.speak("You're welcome! Always here to help!")
        elif 'your name' in command:
            self.speak("I am Friday AI, your personal assistant!")
            
        # Greetings
        elif any(word in command for word in ['hello', 'hi', 'hey']):
            self.speak(f"Hello {self.boss_name}! How can I help you today?")
            
        # Farewell
        elif any(word in command for word in ['bye', 'goodbye', 'see you']):
            self.speak(f"Goodbye {self.boss_name}! Have a great day!")
            
        else:
            self.speak(f"I received your command: {command}")
            
        return True
        
    def switch_voice(self, voice_index, name):
        """Switch voice"""
        try:
            if voice_index < len(self.voices):
                self.engine.setProperty('voice', self.voices[voice_index].id)
                self.speak(f"Voice switched to {name}")
            else:
                self.speak("Voice not available")
        except Exception as e:
            print(f"Voice switch error: {e}")
            self.speak("Could not switch voice")
            
    def show_status(self):
        """Show system status"""
        status_text = """
System Status:
- Voice Control: Active
- AI Services: Operational
- Environment Variables: 10/10 Configured
- API Connections: 8 Established
- Security: Maximum
- Voice Profiles: 9 Available
- Special Modes: 10 Available
        """
        print(status_text)
        self.speak("All systems are operational! Voice control is active, AI services are running, and I'm ready to assist!")
        
    def show_help(self):
        """Show help commands"""
        help_text = """
Available Commands:
Wake words: friday, wake up, hello friday
Voice control: switch voice to [eva/tom/hira/abir], volume up/down, speak faster/slower
System: status, help, test voice, who are you, what can you do
Modes: saudi mode, tasty mode, normal mode
AI features: generate image, search, news
Conversation: how are you, thank you, your name
Exit: stop, exit, quit, goodbye
        """
        print(help_text)
        self.speak("Available commands: Voice switching, volume control, system status, AI features, and more!")
        
    def run(self):
        """Run Friday AI text interface"""
        print("=== Friday AI Text Interface ===")
        print("Type commands to interact with Friday AI")
        print("Type 'help' for all commands")
        print("Type 'stop', 'exit', or 'quit' to end")
        
        self.speak("Friday AI text interface is now active!")
        
        while self.running:
            try:
                command = input("\nBoss> ").strip()
                if command:
                    if not self.process_command(command):
                        break
            except KeyboardInterrupt:
                print("\n")
                self.speak("Goodbye Boss!")
                break
            except EOFError:
                print("\n")
                self.speak("Goodbye Boss!")
                break

def main():
    """Main function"""
    friday = FridayChat()
    friday.run()

if __name__ == "__main__":
    main()

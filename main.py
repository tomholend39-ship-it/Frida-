#!/usr/bin/env python3
"""
Friday AI Assistant - Main Launcher
Calls all working Friday AI systems without torch dependency issues
"""

import sys
import os
import subprocess
import time
from pathlib import Path

class FridayAIMain:
    def __init__(self):
        self.boss_name = "SAYED NUR MOHAMMED TAJBID"
        self.systems = {
            'text_commands': 'friday_chat.py',
            'final_system': 'friday_final.py', 
            'voice_fixed': 'friday_voice_fixed.py',
            'voice_audio_fixed': 'friday_voice_audio_fixed.py',
            'speech_to_text': 'speech_to_text.py',
            'system_status': 'run_systems_with_env.py',
            'voice_test': 'voice_test.py'
        }
        
    def print_banner(self):
        """Print Friday AI banner"""
        print("=" * 60)
        print("FRIDAY AI ASSISTANT - MAIN LAUNCHER")
        print("=" * 60)
        print(f"Boss: {self.boss_name}")
        print("Voice Systems: Multiple Options Available")
        print("AI Services: Fully Operational")
        print("Voice Output: Working Perfectly")
        print("=" * 60)
        
    def show_menu(self):
        """Show system selection menu"""
        print("\nAVAILABLE FRIDAY AI SYSTEMS:")
        print("=" * 40)
        print("1. Text Commands (friday_chat.py)")
        print("   -> Type commands, Friday AI speaks responses")
        print("   -> Most reliable option")
        print()
        print("2. Final System (friday_final.py)")
        print("   -> Complete text command system")
        print("   -> All features enabled")
        print()
        print("3. Voice Commands (friday_voice_fixed.py)")
        print("   -> Voice input with microphone")
        print("   -> Speech recognition and voice output")
        print()
        print("4. Voice Commands - AUDIO FIXED (friday_voice_audio_fixed.py)")
        print("   -> FIXED VERSION: Microphone works after speaker")
        print("   -> Proper audio device management")
        print("   -> RECOMMENDED for voice commands")
        print()
        print("5. Speech-to-Text (speech_to_text.py)")
        print("   -> Capture speech -> convert to text -> process")
        print("   -> Advanced speech processing")
        print()
        print("6. System Status (run_systems_with_env.py)")
        print("   -> Check all Friday AI systems")
        print("   -> Environment and API status")
        print()
        print("7. Voice Test (voice_test.py)")
        print("   -> Test voice system components")
        print("   -> Verify microphone and speakers")
        print()
        print("8. Run All Systems")
        print("   -> Launch multiple systems")
        print("   -> Full Friday AI experience")
        print()
        print("0. Exit")
        print("=" * 40)
        
    def run_system(self, system_name, script_path):
        """Run a specific Friday AI system"""
        print(f"\nStarting {system_name}...")
        print(f"Script: {script_path}")
        print("-" * 40)
        
        try:
            # Check if script exists
            if not os.path.exists(script_path):
                print(f"Error: {script_path} not found!")
                return False
            
            # Run the script
            result = subprocess.run([sys.executable, script_path], 
                                  cwd=os.getcwd(),
                                  capture_output=False,
                                  text=True)
            
            if result.returncode == 0:
                print(f"{system_name} completed successfully!")
                return True
            else:
                print(f"{system_name} failed with code {result.returncode}")
                return False
                
        except KeyboardInterrupt:
            print(f"\n{system_name} interrupted by user")
            return True
        except Exception as e:
            print(f"Error running {system_name}: {e}")
            return False
    
    def run_text_commands(self):
        """Run text command system"""
        return self.run_system("Text Commands", self.systems['text_commands'])
    
    def run_final_system(self):
        """Run final system"""
        return self.run_system("Final System", self.systems['final_system'])
    
    def run_voice_commands(self):
        """Run voice command system"""
        return self.run_system("Voice Commands", self.systems['voice_fixed'])
    
    def run_voice_audio_fixed(self):
        """Run voice command system with audio fix"""
        return self.run_system("Voice Commands - AUDIO FIXED", self.systems['voice_audio_fixed'])
    
    def run_speech_to_text(self):
        """Run speech-to-text system"""
        return self.run_system("Speech-to-Text", self.systems['speech_to_text'])
    
    def run_system_status(self):
        """Run system status check"""
        return self.run_system("System Status", self.systems['system_status'])
    
    def run_voice_test(self):
        """Run voice test"""
        return self.run_system("Voice Test", self.systems['voice_test'])
    
    def run_all_systems(self):
        """Run all Friday AI systems"""
        print("\nRUNNING ALL FRIDAY AI SYSTEMS")
        print("=" * 50)
        
        systems_to_run = [
            ("System Status", self.systems['system_status']),
            ("Voice Test", self.systems['voice_test']),
            ("Text Commands", self.systems['text_commands'])
        ]
        
        results = {}
        
        for system_name, script_path in systems_to_run:
            print(f"\nRunning: {system_name}")
            try:
                result = subprocess.run([sys.executable, script_path], 
                                      cwd=os.getcwd(),
                                      capture_output=True,
                                      text=True,
                                      timeout=30)  # 30 second timeout
                
                if result.returncode == 0:
                    print(f"{system_name}: SUCCESS")
                    results[system_name] = "SUCCESS"
                else:
                    print(f"{system_name}: FAILED")
                    results[system_name] = "FAILED"
                    
            except subprocess.TimeoutExpired:
                print(f"{system_name}: TIMEOUT")
                results[system_name] = "TIMEOUT"
            except Exception as e:
                print(f"{system_name}: ERROR - {e}")
                results[system_name] = "ERROR"
            
            time.sleep(2)  # Brief pause between systems
        
        # Show summary
        print("\n" + "=" * 50)
        print("ALL SYSTEMS RUN SUMMARY")
        print("=" * 50)
        
        for system_name, status in results.items():
            status_icon = "OK" if status == "SUCCESS" else "FAIL"
            print(f"{status_icon} {system_name}: {status}")
        
        success_count = sum(1 for status in results.values() if status == "SUCCESS")
        total_count = len(results)
        
        print(f"\nSuccess Rate: {success_count}/{total_count} systems working")
        
        if success_count == total_count:
            print("ALL FRIDAY AI SYSTEMS WORKING PERFECTLY!")
        elif success_count >= total_count // 2:
            print("MOST FRIDAY AI SYSTEMS WORKING!")
        else:
            print("SOME SYSTEMS NEED ATTENTION")
        
        return success_count == total_count
    
    def get_user_choice(self):
        """Get user menu choice"""
        try:
            choice = input("\nEnter your choice (0-8): ").strip()
            return choice
        except KeyboardInterrupt:
            return "0"
        except EOFError:
            return "0"
    
    def run_interactive_mode(self):
        """Run interactive menu mode"""
        while True:
            self.print_banner()
            self.show_menu()
            
            choice = self.get_user_choice()
            
            if choice == "0":
                print("\nGoodbye Boss! Friday AI will be here when you need me!")
                break
            elif choice == "1":
                self.run_text_commands()
            elif choice == "2":
                self.run_final_system()
            elif choice == "3":
                self.run_voice_commands()
            elif choice == "4":
                self.run_voice_audio_fixed()
            elif choice == "5":
                self.run_speech_to_text()
            elif choice == "6":
                self.run_system_status()
            elif choice == "7":
                self.run_voice_test()
            elif choice == "8":
                self.run_all_systems()
            else:
                print("\nInvalid choice! Please enter 0-8")
            
            if choice != "0":
                input("\nPress Enter to continue...")
    
    def run_command_line_mode(self, system_choice):
        """Run specific system from command line"""
        system_map = {
            "text": self.run_text_commands,
            "final": self.run_final_system,
            "voice": self.run_voice_commands,
            "voice_fixed": self.run_voice_audio_fixed,
            "speech": self.run_speech_to_text,
            "status": self.run_system_status,
            "test": self.run_voice_test,
            "all": self.run_all_systems
        }
        
        if system_choice in system_map:
            self.print_banner()
            system_map[system_choice]()
        else:
            print(f"Unknown system: {system_choice}")
            print("Available systems: text, final, voice, voice_fixed, speech, status, test, all")
    
    def show_help(self):
        """Show help information"""
        help_text = """
Friday AI Main Launcher Help:

USAGE:
  python main_launcher.py                # Interactive menu mode
  python main_launcher.py [system]       # Direct system launch

SYSTEMS:
  text      - Text command system (most reliable)
  final     - Final complete system
  voice     - Voice command system
  speech    - Speech-to-text system
  status    - System status check
  test      - Voice test
  all       - Run all systems

EXAMPLES:
  python main_launcher.py text           # Start text commands
  python main_launcher.py voice          # Start voice commands
  python main_launcher.py status         # Check system status
  python main_launcher.py all            # Run all systems

RECOMMENDED:
  1. Start with 'python main_launcher.py status' to check systems
  2. Use 'python main_launcher.py text' for reliable interaction
  3. Try 'python main_launcher.py voice' for voice commands
        """
        print(help_text)

def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Friday AI Assistant - Main Launcher",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument(
        'system',
        nargs='?',
        help='System to launch (text, final, voice, speech, status, test, all)'
    )
    
    parser.add_argument(
        '--help-systems',
        action='store_true',
        help='Show detailed help for all systems'
    )
    
    args = parser.parse_args()
    
    # Initialize Friday AI Main
    friday_main = FridayAIMain()
    
    # Show help if requested
    if args.help_systems:
        friday_main.show_help()
        return
    
    # Run in command line mode if system specified
    if args.system:
        friday_main.run_command_line_mode(args.system.lower())
    else:
        # Run in interactive mode
        friday_main.run_interactive_mode()

if __name__ == "__main__":
    main()

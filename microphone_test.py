#!/usr/bin/env python3
"""
Microphone Test Script - Diagnose microphone issues
"""

import speech_recognition as sr
import time
import sys

def test_microphone_access():
    """Test microphone access with detailed diagnostics"""
    print("FRIDAY AI - MICROPHONE DIAGNOSTIC TOOL")
    print("=" * 50)
    
    # Step 1: List all available microphones
    print("\n1. LISTING AVAILABLE MICROPHONES:")
    print("-" * 30)
    try:
        mic_list = sr.Microphone.list_microphone_names()
        print(f"Total microphones found: {len(mic_list)}")
        
        for i, mic in enumerate(mic_list):
            print(f"  {i}: {mic}")
            
            # Check if it looks like a microphone
            if any(keyword in mic.lower() for keyword in ['microphone', 'mic', 'input']):
                print(f"    ^ LIKELY MICROPHONE")
        
        if len(mic_list) == 0:
            print("ERROR: No microphones detected!")
            return False
            
    except Exception as e:
        print(f"Error listing microphones: {e}")
        return False
    
    # Step 2: Test each microphone
    print("\n2. TESTING MICROPHONE ACCESS:")
    print("-" * 30)
    
    recognizer = sr.Recognizer()
    working_mics = []
    
    for i in range(min(5, len(mic_list))):  # Test first 5 mics
        try:
            print(f"\nTesting microphone {i}: {mic_list[i][:50]}...")
            
            with sr.Microphone(device_index=i) as source:
                # Adjust for ambient noise
                print("  Adjusting for ambient noise...")
                recognizer.adjust_for_ambient_noise(source, duration=1)
                
                # Try to listen
                print("  Listening (speak now - 3 seconds)...")
                try:
                    audio = recognizer.listen(source, timeout=3, phrase_time_limit=3)
                    print("  ✓ Audio captured successfully!")
                    
                    # Try to recognize
                    try:
                        text = recognizer.recognize_google(audio)
                        print(f"  ✓ Speech recognized: '{text}'")
                        working_mics.append(i)
                    except sr.UnknownValueError:
                        print("  ⚠ Audio captured but speech not recognized")
                        working_mics.append(i)  # Still counts as working
                    except sr.RequestError as e:
                        print(f"  ⚠ Recognition error: {e}")
                        
                except sr.WaitTimeoutError:
                    print("  ✗ Timeout - no speech detected")
                except Exception as e:
                    print(f"  ✗ Listen error: {e}")
                    
        except Exception as e:
            print(f"  ✗ Microphone access error: {e}")
    
    # Step 3: Summary
    print("\n3. SUMMARY:")
    print("-" * 30)
    
    if working_mics:
        print(f"✓ Working microphones found: {working_mics}")
        print("✓ Microphone test PASSED")
        
        # Recommend best microphone
        best_mic = working_mics[0]
        print(f"\nRECOMMENDED: Use microphone index {best_mic}")
        print(f"Name: {mic_list[best_mic]}")
        
        return True
    else:
        print("✗ No working microphones found")
        print("✗ Microphone test FAILED")
        
        print("\nTROUBLESHOOTING STEPS:")
        print("1. Check physical microphone connection")
        print("2. Windows Settings > Privacy > Microphone > Allow apps access")
        print("3. Check if microphone is muted in Volume Mixer")
        print("4. Try a different USB port or microphone")
        print("5. Restart computer")
        
        return False

def main():
    """Main function"""
    success = test_microphone_access()
    
    print("\n" + "=" * 50)
    if success:
        print("MICROPHONE TEST: SUCCESS")
        print("Your microphone is working with Friday AI!")
    else:
        print("MICROPHONE TEST: FAILED")
        print("Please follow the troubleshooting steps above.")
    
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()

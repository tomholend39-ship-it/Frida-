#!/usr/bin/env python3
"""
Friday AI - Voice Test
"""

import speech_recognition as sr
import pyttsx3

def test_voice_system():
    """Test voice system components"""
    print("=== Friday AI Voice Test ===")
    
    # Test text-to-speech
    print("\n1. Testing Text-to-Speech...")
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        print(f"   Available voices: {len(voices)}")
        
        for i, voice in enumerate(voices):
            print(f"   {i}: {voice.name}")
        
        # Test speech
        engine.say("Voice test successful! Friday AI is working!")
        engine.runAndWait()
        print("   Text-to-speech: OK")
        
    except Exception as e:
        print(f"   Text-to-speech error: {e}")
    
    # Test speech recognition
    print("\n2. Testing Speech Recognition...")
    try:
        recognizer = sr.Recognizer()
        mic = sr.Microphone()
        
        with mic as source:
            print("   Adjusting for ambient noise...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            
            print("   Listening for 3 seconds...")
            audio = recognizer.listen(source, timeout=3, phrase_time_limit=3)
            
            print("   Recognizing speech...")
            try:
                text = recognizer.recognize_google(audio)
                print(f"   Recognized: '{text}'")
                print("   Speech recognition: OK")
            except sr.UnknownValueError:
                print("   Could not understand audio")
            except sr.RequestError:
                print("   API error")
                
    except Exception as e:
        print(f"   Speech recognition error: {e}")
    
    # Test voice switching
    print("\n3. Testing Voice Switching...")
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        
        if len(voices) >= 2:
            # Test voice 1
            engine.setProperty('voice', voices[0].id)
            engine.say("Voice 1 test")
            engine.runAndWait()
            
            # Test voice 2
            engine.setProperty('voice', voices[1].id)
            engine.say("Voice 2 test")
            engine.runAndWait()
            
            print("   Voice switching: OK")
        else:
            print("   Not enough voices for switching test")
            
    except Exception as e:
        print(f"   Voice switching error: {e}")
    
    print("\n=== Voice Test Complete ===")

if __name__ == "__main__":
    test_voice_system()

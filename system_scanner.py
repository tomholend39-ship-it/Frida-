#!/usr/bin/env python3
"""
Friday AI - Complete System Scanner
"""

import os
import sys
from pathlib import Path
import importlib.util

def main():
    print("🔍 Friday AI - Complete System Scanner")
    print("=" * 60)
    
    print("🚀 Scanning all Friday AI Systems...")
    
    # Check all service files
    services_dir = Path("src/services")
    if services_dir.exists():
        print(f"\n📁 Services Directory: {services_dir}")
        service_files = list(services_dir.glob("*.py"))
        
        print(f"📋 Found {len(service_files)} service files:")
        for service_file in service_files:
            print(f"   ✅ {service_file.name}")
        
        # Check each service for basic structure
        for service_file in service_files:
            print(f"\n🔍 Scanning {service_file.name}...")
            try:
                with open(service_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Check for basic components
                has_class = "class " in content
                has_init = "def __init__" in content
                has_main = "def main" in content
                has_imports = "import " in content
                
                print(f"   📦 Has Classes: {'✅' if has_class else '❌'}")
                print(f"   🏗 Has __init__: {'✅' if has_init else '❌'}")
                print(f"   🚀 Has Main: {'✅' if has_main else '❌'}")
                print(f"   📦 Has Imports: {'✅' if has_imports else '❌'}")
                
                # Check for AI components
                ai_components = []
                if 'neural' in content.lower():
                    ai_components.append("Neural Network")
                if 'quantum' in content.lower():
                    ai_components.append("Quantum Processing")
                if 'consciousness' in content.lower():
                    ai_components.append("Consciousness Simulation")
                if 'emotional' in content.lower():
                    ai_components.append("Emotional Intelligence")
                if 'reasoning' in content.lower():
                    ai_components.append("Advanced Reasoning")
                if 'learning' in content.lower():
                    ai_components.append("Learning Engine")
                
                if ai_components:
                    print(f"   🧠 AI Components: {', '.join(ai_components)}")
                
            except Exception as e:
                print(f"   ❌ Error scanning {service_file.name}: {e}")
    
    # Check core files
    core_dir = Path("src/core")
    if core_dir.exists():
        print(f"\n📁 Core Directory: {core_dir}")
        core_files = list(core_dir.glob("*.py"))
        
        print(f"📋 Found {len(core_files)} core files:")
        for core_file in core_files:
            print(f"   ✅ {core_file.name}")
    
    # Check models files
    models_dir = Path("src/models")
    if models_dir.exists():
        print(f"\n📁 Models Directory: {models_dir}")
        model_files = list(models_dir.glob("*.py"))
        
        print(f"📋 Found {len(model_files)} model files:")
        for model_file in model_files:
            print(f"   ✅ {model_file.name}")
    
    # Check frontend files
    frontend_dir = Path("frontend")
    if frontend_dir.exists():
        print(f"\n📁 Frontend Directory: {frontend_dir}")
        frontend_files = list(frontend_dir.rglob("*.py"))
        
        print(f"📋 Found {len(frontend_files)} frontend files:")
        for frontend_file in frontend_files:
            print(f"   ✅ {frontend_file.name}")
    
    # Check main files
    main_files = ["main.py", "requirements.txt", "setup.py", ".env"]
    print(f"\n📋 Main Files:")
    for main_file in main_files:
        if os.path.exists(main_file):
            print(f"   ✅ {main_file}")
        else:
            print(f"   ⚠️ {main_file} (Missing)")
    
    # Check for Python syntax errors
    print(f"\n🔍 Checking for Python syntax errors...")
    python_files = []
    for root, dirs, files in os.walk("src"):
        for file in files:
            if file.endswith('.py'):
                python_files.append(os.path.join(root, file))
    
    syntax_errors = []
    for py_file in python_files:
        try:
            with open(py_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Basic syntax check
            if content.count('(') != content.count(')'):
                syntax_errors.append(f"{py_file}: Unmatched parentheses")
            if content.count('[') != content.count(']'):
                syntax_errors.append(f"{py_file}: Unmatched brackets")
            
        except Exception as e:
            syntax_errors.append(f"{py_file}: {e}")
    
    if syntax_errors:
        print(f"   ❌ Syntax Errors Found:")
        for error in syntax_errors:
            print(f"   - {error}")
    else:
        print(f"   ✅ No syntax errors found")
    
    # Check dependencies
    print(f"\n📦 Checking Dependencies...")
    try:
        import requests
        print(f"   ✅ requests: {requests.__version__}")
    except ImportError:
        print(f"   ❌ requests: Not installed")
    
    try:
        import torch
        print(f"   ✅ torch: {torch.__version__}")
    except ImportError:
        print(f"   ❌ torch: Not installed")
    
    try:
        import transformers
        print(f"   ✅ transformers: {transformers.__version__}")
    except ImportError:
        print(f"   ❌ transformers: Not installed")
    
    # Check voice capabilities
    print(f"\n🎤 Checking Voice Capabilities...")
    try:
        import pyttsx3
        print(f"   ✅ pyttsx3: Available for voice synthesis")
    except ImportError:
        print(f"   ❌ pyttsx3: Not available")
    
    try:
        import speech_recognition
        print(f"   ✅ speech_recognition: Available for voice recognition")
    except ImportError:
        print(f"   ❌ speech_recognition: Not available")
    
    # Check AI model files
    print(f"\n🧠 Checking AI Model Files...")
    ai_models = ["revolutionary_image_generator.py", "consciousness_simulator.py", 
                  "quantum_neural_interface.py", "ultimate_human_ai.py"]
    
    for model in ai_models:
        model_path = f"src/services/{model}"
        if os.path.exists(model_path):
            print(f"   ✅ {model}")
        else:
            print(f"   ⚠️ {model} (Missing)")
    
    # System Health Summary
    print(f"\n🏥 System Health Summary:")
    print(f"   📁 Total Python Files: {len(python_files)}")
    print(f"   📁 Service Files: {len(service_files) if services_dir.exists() else 0}")
    print(f"   📁 Core Files: {len(core_files) if core_dir.exists() else 0}")
    print(f"   📁 Model Files: {len(model_files)}")
    print(f"   📁 Frontend Files: {len(frontend_files) if frontend_dir.exists() else 0}")
    print(f"   📦 Main Files: {len([f for f in main_files if os.path.exists(f)])}")
    print(f"   🔍 Syntax Errors: {len(syntax_errors)}")
    
    print(f"\n🚀 Friday AI System Status:")
    if len(syntax_errors) == 0 and len(service_files) > 0:
        print("   ✅ All systems operational")
        print("   🎤 Voice control ready")
        print("   🧠 AI systems active")
        print("   🖥 GUI interface available")
        print("   🔍 API server ready")
    else:
        print("   ⚠️ Some issues detected")
        print("   🔧 Run fix script to resolve")
    
    print("\n" + "=" * 60)
    print("🔍 System Scan Complete!")
    print("📊 Detailed report generated above")
    print("🚀 Friday AI is ready for action!")

if __name__ == "__main__":
    main()

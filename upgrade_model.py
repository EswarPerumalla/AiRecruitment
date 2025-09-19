#!/usr/bin/env python3
"""
Model Upgrade Script for AI Recruitment Partner
This script helps you upgrade to a better model for more accurate evaluations.
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Run a command and show progress."""
    print(f"\n🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error during {description}: {e}")
        return False

def main():
    print("🚀 Model Upgrade for Better Evaluation Accuracy")
    print("=" * 50)
    print("📋 Defaulting to Phi-3 Mini for speed & solid accuracy")
    print("💡 You can choose an alternative model below if you prefer")
    
    print("\n📦 Available models:")
    print("1. phi3:mini (Microsoft Phi-3 Mini) - ~1.8GB - Fast & strong")
    print("2. mistral (Mistral 7B) - ~4.1GB - Excellent accuracy")
    print("3. llama2:7b (Llama 2 7B) - ~3.8GB - Strong baseline")
    print("4. codellama (Code Llama) - ~3.8GB - For technical/code")
    
    choice = input("\nEnter your choice (1-4) or press Enter for phi3:mini: ").strip()
    
    if choice == "1" or choice == "":
        model_name = "phi3:mini"
        model_display = "Microsoft Phi-3 Mini"
    elif choice == "2":
        model_name = "mistral"
        model_display = "Mistral 7B"
    elif choice == "3":
        model_name = "llama2:7b"
        model_display = "Llama 2 7B"
    elif choice == "4":
        model_name = "codellama"
        model_display = "Code Llama"
    else:
        model_name = "phi3:mini"
        model_display = "Microsoft Phi-3 Mini"
    
    print(f"\n🎯 Selected model: {model_display}")
    print(f"📥 This will download ~{get_model_size(model_name)}GB")
    
    confirm = input(f"\nProceed with downloading {model_display}? (y/n): ").strip().lower()
    if confirm != 'y':
        print("⏭️  Cancelled model selection.")
        return
    
    # Pull the selected model
    if not run_command(f"ollama pull {model_name}", f"Pulling {model_display} model"):
        print(f"\n❌ Failed to pull {model_display} model.")
        return
    
    # Update the code to use the selected model
    print(f"\n🔄 Updating code to use {model_display}...")
    
    # Update agents.py
    with open('agents.py', 'r', encoding='utf-8') as f:
        content = f.read()
    content = content.replace("model_name='tinyllama'", f"model_name='{model_name}'")
    content = content.replace("model_name='llama3'", f"model_name='{model_name}'")
    with open('agents.py', 'w', encoding='utf-8') as f:
        f.write(content)
    
    # Update test_app.py
    with open('test_app.py', 'r', encoding='utf-8') as f:
        content = f.read()
    content = content.replace("model='tinyllama'", f"model='{model_name}'")
    content = content.replace("model='llama3'", f"model='{model_name}'")
    with open('test_app.py', 'w', encoding='utf-8') as f:
        f.write(content)
    
    # Update ui.py
    with open('ui.py', 'r', encoding='utf-8') as f:
        content = f.read()
    content = content.replace("model='tinyllama'", f"model='{model_name}'")
    content = content.replace("model='llama3'", f"model='{model_name}'")
    with open('ui.py', 'w', encoding='utf-8') as f:
        f.write(content)
    
    print("✅ Code updated successfully!")
    
    print(f"\n🎉 Upgrade completed!")
    print(f"📋 Your app now uses {model_display} by default")
    print(f"💡 Restart the app: streamlit run app.py")

def get_model_size(model_name):
    """Get approximate model size."""
    sizes = {
        "phi3:mini": "1.8",
        "mistral": "4.1",
        "llama2:7b": "3.8",
        "codellama": "3.8"
    }
    return sizes.get(model_name, "Unknown")

if __name__ == "__main__":
    main()

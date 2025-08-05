#!/usr/bin/env python3
"""
Simple 50-iteration script for Windows Notepad fDOM exploration
"""

import subprocess
import sys
import time

def main():
    """Run 50 iterations on Windows Notepad"""
    
    # Windows Notepad path (NOT Notepad++)
    notepad_path = r"C:\Program Files\WindowsApps\Microsoft.WindowsNotepad_11.2504.62.0_x64__8wekyb3d8bbwe\Notepad\Notepad.exe"
    
    print("🎓 Assignment 14 - Windows Notepad fDOM Exploration")
    print("=" * 60)
    print("📋 Target: Windows Notepad (NOT Notepad++)")
    print(f"📁 Path: {notepad_path}")
    print("🎯 Goal: 50 iterations with actual clicking")
    print("=" * 60)
    
    # Command to run fDOM system
    cmd = [
        r"C:\ProgramData\miniconda3\envs\AIMLDL\python.exe",
        "utils/fdom/element_interactor.py",
        "--app-name", notepad_path,
        "--interactive"
    ]
    
    print("🚀 Launching fDOM system...")
    print("=" * 60)
    print("📝 Instructions:")
    print("1. The system will launch Windows Notepad")
    print("2. You'll see a table of UI elements")
    print("3. Type numbers 1-50 to click elements")
    print("4. Type '-1' for auto-explore mode")
    print("5. Type 'quit' to exit")
    print("=" * 60)
    
    try:
        # Run the fDOM system
        subprocess.run(cmd, check=True)
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Error running fDOM system: {e}")
        return False
    except KeyboardInterrupt:
        print("\n⏹️ Process interrupted by user")
        return True
    
    return True

if __name__ == "__main__":
    success = main()
    
    if success:
        print("✅ fDOM exploration completed!")
        print("📁 Check apps/notepad/fdom.json for results")
    else:
        print("❌ Exploration failed")
        sys.exit(1) 
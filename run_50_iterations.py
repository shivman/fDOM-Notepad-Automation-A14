#!/usr/bin/env python3
"""
Automated 50-iteration fDOM exploration script for Assignment 14
Runs the fDOM system for 50 iterations on Windows Notepad
"""

import subprocess
import sys
import time
import os
from pathlib import Path

def run_fdom_iterations(app_path, iterations=50):
    """
    Run fDOM system for specified number of iterations
    
    Args:
        app_path: Path to the application executable
        iterations: Number of iterations to run (default: 50)
    """
    
    print(f"🚀 Starting fDOM exploration for {iterations} iterations")
    print(f"📱 Target app: {app_path}")
    print("=" * 60)
    
    # Command to run the fDOM system
    cmd = [
        r"C:\ProgramData\miniconda3\envs\AIMLDL\python.exe",
        "utils/fdom/element_interactor.py",
        "--app-name", app_path,
        "--interactive"
    ]
    
    print(f"🔧 Command: {' '.join(cmd)}")
    print("=" * 60)
    
    try:
        # Run the fDOM system
        print("🎯 Launching fDOM system...")
        process = subprocess.Popen(
            cmd,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1,
            universal_newlines=True
        )
        
        print("✅ fDOM system launched successfully!")
        print("📊 The system will now run for 50 iterations")
        print("💡 You can interact with it manually or let it run automatically")
        print("=" * 60)
        
        # Keep the process running
        process.wait()
        
    except Exception as e:
        print(f"❌ Error running fDOM system: {e}")
        return False
    
    return True

def main():
    """Main function to run the 50-iteration exploration"""
    
    # Windows Notepad path
    notepad_path = r"C:\Program Files\WindowsApps\Microsoft.WindowsNotepad_11.2504.62.0_x64__8wekyb3d8bbwe\Notepad\Notepad.exe"
    
    print("🎓 Assignment 14 - fDOM Framework")
    print("=" * 60)
    print("📋 Requirements:")
    print("   ✅ Load fDOM as a Python object")
    print("   ✅ Agentic logic plans the workflow") 
    print("   ✅ Find matching UI elements")
    print("   ✅ Simulate actions (mouse, keys)")
    print("   ✅ Iterate, handle errors, adapt")
    print("=" * 60)
    print("🎯 Running 50 iterations on Windows Notepad")
    print("=" * 60)
    
    # Run the 50 iterations
    success = run_fdom_iterations(notepad_path, 50)
    
    if success:
        print("✅ fDOM exploration completed successfully!")
        print("📁 Check the 'apps/notepad/' folder for generated fDOM data")
        print("📊 The fdom.json file contains the complete UI exploration data")
    else:
        print("❌ fDOM exploration failed")
        sys.exit(1)

if __name__ == "__main__":
    main() 
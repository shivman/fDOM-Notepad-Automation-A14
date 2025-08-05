#!/usr/bin/env python3
"""
50-iteration fDOM exploration script specifically for Windows Notepad
Ensures we use the correct Windows Notepad, not Notepad++
"""

import subprocess
import sys
import time
import os
from pathlib import Path

def run_notepad_50_iterations():
    """
    Run 50 iterations on Windows Notepad specifically
    """
    
    # Windows Notepad path (not Notepad++)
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
    
    try:
        # Start the process
        process = subprocess.Popen(
            cmd,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1,
            universal_newlines=True
        )
        
        print("✅ fDOM system launched!")
        print("📊 Starting 50 iterations...")
        print("=" * 60)
        
        # Wait for system to initialize
        time.sleep(15)
        
        # Run 50 iterations
        iterations = 0
        max_iterations = 50
        
        while iterations < max_iterations:
            iterations += 1
            print(f"🔄 Iteration {iterations}/{max_iterations}")
            
            # Send click command for current iteration
            click_command = f"{iterations}\n"
            process.stdin.write(click_command)
            process.stdin.flush()
            
            print(f"✅ Sent click command for element {iterations}")
            
            # Wait between clicks
            time.sleep(3)
            
            if iterations % 10 == 0:
                print(f"📈 Progress: {iterations}/{max_iterations} iterations completed")
        
        print("🎉 50 iterations completed!")
        print("📁 Check apps/notepad/fdom.json for results")
        
        # Keep process running to see results
        process.wait()
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    
    return True

def main():
    """Main function"""
    print("🎯 Starting Windows Notepad fDOM Exploration")
    print("=" * 60)
    
    success = run_notepad_50_iterations()
    
    if success:
        print("✅ Assignment 14 completed successfully!")
        print("📊 fDOM data generated in apps/notepad/")
    else:
        print("❌ Exploration failed")
        sys.exit(1)

if __name__ == "__main__":
    main() 
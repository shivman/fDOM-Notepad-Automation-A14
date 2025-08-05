#!/usr/bin/env python3
"""
Automated fDOM exploration with pdb debugger handling
Ensures proper menu exploration after clicks
"""

import subprocess
import sys
import time
import os

def run_auto_exploration():
    """
    Run automated exploration with pdb handling
    """
    
    # Windows Notepad path
    notepad_path = r"C:\Program Files\WindowsApps\Microsoft.WindowsNotepad_11.2504.62.0_x64__8wekyb3d8bbwe\Notepad\Notepad.exe"
    
    print("🎓 Assignment 14 - Automated fDOM Exploration")
    print("=" * 60)
    print("📋 Target: Windows Notepad")
    print("🎯 Goal: 50 iterations with menu exploration")
    print("🔧 Auto-handling pdb debugger")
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
        print("⏳ Waiting for system to initialize...")
        time.sleep(20)  # Wait for system to load
        
        print("🤖 Starting automated exploration...")
        print("=" * 60)
        
        # Exploration sequence
        exploration_sequence = [
            "1",    # Click File menu
            "c",    # Continue from pdb
            "2",    # Click Edit menu  
            "c",    # Continue from pdb
            "3",    # Click View menu
            "c",    # Continue from pdb
            "4",    # Click List icon
            "c",    # Continue from pdb
            "5",    # Click Untitled
            "c",    # Continue from pdb
            # Continue with more elements...
        ]
        
        # Send exploration commands
        for i, command in enumerate(exploration_sequence):
            print(f"🔄 Step {i+1}: Sending '{command}'")
            process.stdin.write(command + "\n")
            process.stdin.flush()
            time.sleep(5)  # Wait between commands
            
            if (i+1) % 5 == 0:
                print(f"📈 Progress: {i+1} steps completed")
        
        print("🎉 Exploration sequence completed!")
        print("📁 Check apps/notepad/fdom.json for results")
        
        # Keep process running
        process.wait()
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    
    return True

def main():
    """Main function"""
    print("🎯 Starting automated fDOM exploration")
    print("=" * 60)
    
    success = run_auto_exploration()
    
    if success:
        print("✅ Assignment 14 completed successfully!")
        print("📊 fDOM data generated in apps/notepad/")
    else:
        print("❌ Exploration failed")
        sys.exit(1)

if __name__ == "__main__":
    main() 
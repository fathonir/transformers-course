#!/usr/bin/env python3
import os
import subprocess
import sys

def get_available_scripts():
    """Discover python scripts in the current directory excluding main.py."""
    files = os.listdir(".")
    scripts = [f for f in files if f.endswith(".py") and f != "main.py"]
    scripts.sort()
    return scripts

def main():
    scripts = get_available_scripts()
    if not scripts:
        print("No executable Python scripts found.")
        return

    print("=== Learn Transformers Script Runner ===")
    for index, script in enumerate(scripts, start=1):
        print(f"{index}. {script}")
    print("q. Quit")

    choice = input("\nSelect a script to run (number): ").strip()
    if choice.lower() in ["q", "quit", "exit"]:
        print("Exiting.")
        return

    if choice.isdigit():
        idx = int(choice) - 1
        if 0 <= idx < len(scripts):
            target_script = scripts[idx]
            print(f"\n--- Executing {target_script} ---\n")
            subprocess.run([sys.executable, target_script])
        else:
            print("Invalid selection number.")
    else:
        print("Invalid input.")

if __name__ == "__main__":
    main()

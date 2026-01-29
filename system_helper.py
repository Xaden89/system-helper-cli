#!/usr/bin/env python3

import os
import shutil
import subprocess

def list_files(path="."):
    print(f"\nListing files in: {os.path.abspath(path)}\n")
    try:
        for item in os.listdir(path):
            print(item)
    except FileNotFoundError:
        print("That directory does not exist.")
    except PermissionError:
        print("Permission denied.")

def disk_usage():
    total, used, free = shutil.disk_usage("/")
    print("\nDisk usage:")
    print(f"Total: {total // (1024**3)} GB")
    print(f"Used:  {used // (1024**3)} GB")
    print(f"Free:  {free // (1024**3)} GB")

def running_processes():
    print("\nShowing running processes (first 15):\n")
    try:
        result = subprocess.run(
            ["ps", "aux"],
            capture_output=True,
            text=True,
            check=True
        )
        lines = result.stdout.splitlines()
        for line in lines[:16]:
            print(line)
    except Exception as e:
        print("Could not retrieve processes:", e)

def main():
    print("System Helper CLI")
    print("-----------------")
    print("1. List files")
    print("2. Disk usage")
    print("3. Running processes")
    print("4. Quit")

    while True:
        choice = input("\nChoose an option (1-4): ").strip()

        if choice == "1":
            path = input("Enter directory path (or leave blank for current): ").strip()
            list_files(path if path else ".")
        elif choice == "2":
            disk_usage()
        elif choice == "3":
            running_processes()
        elif choice == "4":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()

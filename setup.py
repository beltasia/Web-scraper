#!/usr/bin/env python3
"""
Setup and installation helper
"""

import subprocess
import sys
import os
from pathlib import Path


def run_command(cmd, description):
    """Run a command and report results"""
    print(f"\n{description}...")
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✓ {description} successful")
            return True
        else:
            print(f"✗ {description} failed")
            if result.stderr:
                print(f"  Error: {result.stderr}")
            return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def main():
    """Main setup function"""
    print("=" * 60)
    print("Web Scraper Setup")
    print("=" * 60)
    
    # Check Python version
    print(f"\nPython version: {sys.version}")
    if sys.version_info < (3, 8):
        print("✗ Python 3.8+ required")
        sys.exit(1)
    
    # Check if we're in the right directory
    if not Path("requirements.txt").exists():
        print("\n✗ Please run this from the project root directory")
        sys.exit(1)
    
    # Install dependencies
    success = run_command(
        f"{sys.executable} -m pip install -r requirements.txt",
        "Installing dependencies"
    )
    
    if not success:
        print("\n✗ Failed to install dependencies")
        sys.exit(1)
    
    # Create directories
    print("\nCreating directories...")
    directories = ["output", "config", "logs"]
    for d in directories:
        Path(d).mkdir(exist_ok=True)
        print(f"  ✓ {d}/")
    
    # Run tests
    print("\n" + "=" * 60)
    print("Running tests...")
    print("=" * 60)
    
    run_command(f"{sys.executable} tests/test_scraper.py", "Running unit tests")
    
    # Print next steps
    print("\n" + "=" * 60)
    print("Setup Complete!")
    print("=" * 60)
    print("\nNext steps:")
    print("  1. GUI:     python examples/example5_gui.py")
    print("  2. Basic:   python examples/example1_basic_scraping.py")
    print("  3. CLI:     python main.py --help")
    print("\nFor more help, see QUICKSTART.md")
    print("=" * 60)


if __name__ == "__main__":
    main()

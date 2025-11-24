#!/usr/bin/env python3
"""
Build script for creating a PyInstaller executable with ChromeDriver bundled.
"""

import os
import sys
import platform
import subprocess
import zipfile
import urllib.request
from pathlib import Path


def print_header(message):
    """Print a formatted header message."""
    print("\n" + "=" * 60)
    print(message)
    print("=" * 60 + "\n")


def check_chromedriver():
    """Check if ChromeDriver exists locally."""
    chromedriver_name = 'chromedriver.exe' if sys.platform == 'win32' else 'chromedriver'
    chromedriver_path = Path(chromedriver_name)
    return chromedriver_path.exists(), chromedriver_path


def get_chrome_version():
    """Try to detect the installed Chrome version."""
    try:
        if sys.platform == 'linux':
            commands = [
                ['google-chrome', '--version'],
                ['chromium-browser', '--version'],
                ['chromium', '--version']
            ]
        elif sys.platform == 'darwin':
            commands = [
                ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '--version']
            ]
        elif sys.platform == 'win32':
            commands = [
                ['reg', 'query', 'HKEY_CURRENT_USER\\Software\\Google\\Chrome\\BLBeacon', '/v', 'version']
            ]
        else:
            return None
        
        for cmd in commands:
            try:
                result = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
                if result.returncode == 0:
                    version = result.stdout.strip()
                    print(f"✓ Detected Chrome version: {version}")
                    return version
            except (subprocess.SubprocessError, FileNotFoundError):
                continue
        
        return None
    except Exception as e:
        print(f"Warning: Could not detect Chrome version: {e}")
        return None


def download_chromedriver():
    """Provide instructions for downloading ChromeDriver."""
    print("\n" + "!" * 60)
    print("ChromeDriver not found!")
    print("!" * 60)
    print("\nPlease download ChromeDriver manually:\n")
    print("1. Check your Chrome version:")
    
    chrome_version = get_chrome_version()
    
    print("\n2. Download matching ChromeDriver from:")
    print("   https://googlechromelabs.github.io/chrome-for-testing/")
    print("   or")
    print("   https://chromedriver.chromium.org/downloads")
    
    print("\n3. Extract the 'chromedriver' binary to this directory:")
    print(f"   {Path.cwd()}")
    
    print("\n4. Run this build script again")
    print("\n" + "!" * 60 + "\n")
    
    # Offer to open browser
    response = input("Would you like to open the download page in your browser? (y/n): ")
    if response.lower() in ['y', 'yes']:
        import webbrowser
        webbrowser.open('https://googlechromelabs.github.io/chrome-for-testing/')
    
    sys.exit(1)


def install_pyinstaller():
    """Install PyInstaller if not already installed."""
    print("Checking for PyInstaller...")
    try:
        import PyInstaller
        print("✓ PyInstaller is already installed")
        return True
    except ImportError:
        print("Installing PyInstaller...")
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pyinstaller'])
            print("✓ PyInstaller installed successfully")
            return True
        except subprocess.CalledProcessError as e:
            print(f"✗ Failed to install PyInstaller: {e}")
            return False


def build_executable(chromedriver_path):
    """Build the executable using PyInstaller."""
    print("Building executable with PyInstaller...")
    
    # Determine the add-binary syntax based on OS
    if sys.platform == 'win32':
        binary_arg = f"{chromedriver_path};."
    else:
        binary_arg = f"{chromedriver_path}:."
    
    # PyInstaller command
    cmd = [
        'pyinstaller',
        '--onefile',
        '--name', 'wikipedia_scraper',
        '--add-binary', binary_arg,
        '--hidden-import', 'selenium',
        'wikipedia_scraper.py'
    ]
    
    print(f"\nRunning: {' '.join(cmd)}\n")
    
    try:
        result = subprocess.run(cmd, check=True)
        return result.returncode == 0
    except subprocess.CalledProcessError as e:
        print(f"✗ Build failed: {e}")
        return False


def main():
    """Main build process."""
    print_header("Building Wikipedia Scraper with PyInstaller")
    
    # Check Python version
    if sys.version_info < (3, 7):
        print("✗ Python 3.7+ is required")
        sys.exit(1)
    
    print(f"✓ Python {sys.version.split()[0]}")
    print(f"✓ Platform: {platform.system()} {platform.machine()}")
    
    # Check for ChromeDriver
    print("\nChecking for ChromeDriver...")
    exists, chromedriver_path = check_chromedriver()
    
    if not exists:
        download_chromedriver()
    else:
        print(f"✓ ChromeDriver found: {chromedriver_path.absolute()}")
        
        # Make it executable on Unix-like systems
        if sys.platform != 'win32':
            os.chmod(chromedriver_path, 0o755)
            print("✓ ChromeDriver is executable")
    
    # Install PyInstaller
    print()
    if not install_pyinstaller():
        sys.exit(1)
    
    # Build executable
    print()
    if not build_executable(chromedriver_path):
        sys.exit(1)
    
    # Success message
    print_header("Build Complete!")
    
    dist_path = Path('dist') / 'wikipedia_scraper'
    if sys.platform == 'win32':
        dist_path = Path('dist') / 'wikipedia_scraper.exe'
    
    print(f"Executable location: {dist_path.absolute()}")
    print(f"\nTo run:")
    
    if sys.platform == 'win32':
        print(f"  {dist_path}")
    else:
        print(f"  ./{dist_path}")
    
    print("\nNote: Chrome browser must still be installed on any machine")
    print("      where you run this executable.")
    print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nBuild cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


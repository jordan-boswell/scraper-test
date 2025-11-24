#!/usr/bin/env python3
"""
Simple Wikipedia scraper using Selenium to verify setup.
"""

import os
import sys
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def get_chromedriver_path():
    """
    Get the ChromeDriver path, supporting both regular execution and PyInstaller.
    
    Returns:
        str or None: Path to chromedriver executable, or None to let Selenium auto-manage
    """
    # Check if running as PyInstaller bundle
    if getattr(sys, 'frozen', False):
        # Running as compiled executable
        bundle_dir = sys._MEIPASS
        chromedriver_name = 'chromedriver.exe' if sys.platform == 'win32' else 'chromedriver'
        chromedriver_path = os.path.join(bundle_dir, chromedriver_name)
        
        if os.path.exists(chromedriver_path):
            print(f"Using bundled ChromeDriver: {chromedriver_path}")
            return chromedriver_path
        else:
            print("Warning: Running as bundle but ChromeDriver not found in bundle")
            return None
    
    # Check if chromedriver is in the same directory as the script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    chromedriver_name = 'chromedriver.exe' if sys.platform == 'win32' else 'chromedriver'
    local_chromedriver = os.path.join(script_dir, chromedriver_name)
    
    if os.path.exists(local_chromedriver):
        print(f"Using local ChromeDriver: {local_chromedriver}")
        return local_chromedriver
    
    # Let Selenium Manager handle it automatically
    print("Using Selenium Manager for automatic ChromeDriver management")
    return None


def scrape_wikipedia():
    """Visit Wikipedia and extract some content to verify Selenium is working."""
    
    # Set up Chrome options
    chrome_options = Options()
    chrome_options.add_argument('--headless')  # Run in headless mode (no GUI)
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    chrome_options.add_argument('--disable-gpu')
    
    # Initialize the Chrome driver
    print("Initializing Chrome driver...")
    
    chromedriver_path = get_chromedriver_path()
    
    if chromedriver_path:
        # Use explicit ChromeDriver path (for PyInstaller or local chromedriver)
        service = Service(executable_path=chromedriver_path)
        driver = webdriver.Chrome(service=service, options=chrome_options)
    else:
        # Let Selenium Manager handle it automatically
        driver = webdriver.Chrome(options=chrome_options)
    
    try:
        # Navigate to Wikipedia
        url = "https://www.wikipedia.org"
        print(f"\nNavigating to {url}...")
        driver.get(url)
        
        # Wait for the page to load
        wait = WebDriverWait(driver, 10)
        
        # Get the page title
        print(f"\n✓ Page Title: {driver.title}")
        
        # Extract the main heading
        main_heading = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "h1.central-textlogo"))
        )
        print(f"✓ Main Heading: {main_heading.text}")
        
        # Extract the tagline/subtitle
        try:
            tagline = driver.find_element(By.CSS_SELECTOR, "strong.jsl10n")
            print(f"✓ Tagline: {tagline.text}")
        except:
            print("✓ Tagline not found (site structure may have changed)")
        
        # Count language options available
        language_links = driver.find_elements(By.CSS_SELECTOR, "div.central-featured-lang")
        print(f"✓ Number of featured languages: {len(language_links)}")
        
        # Get a few language names
        if language_links:
            print("\n✓ Sample languages available:")
            for lang in language_links[:5]:
                lang_name = lang.find_element(By.CSS_SELECTOR, "strong")
                print(f"  - {lang_name.text}")
        
        # Get current URL
        print(f"\n✓ Current URL: {driver.current_url}")
        
        print("\n" + "="*60)
        print("SUCCESS! Selenium is working correctly with Chrome.")
        print("="*60)
        
    except Exception as e:
        print(f"\n✗ Error occurred: {str(e)}")
        print(f"✗ Error type: {type(e).__name__}")
        raise
        
    finally:
        # Close the browser
        print("\nClosing browser...")
        driver.quit()


if __name__ == "__main__":
    scrape_wikipedia()


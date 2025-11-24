# Wikipedia Scraper Test

A simple Python script using Selenium to verify Chrome automation is working correctly.

## Setup

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Make sure Chrome (or Chromium) is installed on your system. Selenium will automatically download and manage the appropriate ChromeDriver using its built-in Selenium Manager.

## Usage

### Run directly with Python:
```bash
python wikipedia_scraper.py
```

### Build as standalone executable:
```bash
python build.py
```

Then run the executable:
```bash
./dist/wikipedia_scraper
```

See `PYINSTALLER_GUIDE.md` for detailed PyInstaller instructions.

The script will:
- Launch Chrome in headless mode (no GUI)
- Navigate to Wikipedia
- Extract and print various elements from the page
- Verify that Selenium is working correctly

## Features

- **Headless mode**: Runs without opening a visible browser window
- **Auto ChromeDriver management**: Selenium Manager automatically handles ChromeDriver (no manual setup needed)
- **Explicit waits**: Uses WebDriverWait for reliable element detection
- **Error handling**: Gracefully handles errors and cleans up resources

## Output

The script prints:
- Page title
- Main heading
- Tagline
- Number of featured languages
- Sample language names
- Current URL
- Success/error status


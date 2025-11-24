# PyInstaller Guide for Wikipedia Scraper

This guide explains how to bundle the Wikipedia scraper with PyInstaller so it can run as a standalone executable.

## The Problem with Selenium + PyInstaller

When you run the script normally, Selenium automatically downloads ChromeDriver at runtime. However, when bundled with PyInstaller, this **doesn't work** because:

1. The bundled executable may not have internet access
2. Selenium Manager might not work in the frozen environment
3. Runtime downloads can fail in production environments

## The Solution

Bundle ChromeDriver directly with your executable.

## Step-by-Step Instructions

### 1. Download ChromeDriver

You need to download ChromeDriver that matches your Chrome version.

**Find your Chrome version:**
```bash
google-chrome --version
# Or on some systems:
chromium-browser --version
```

**Download ChromeDriver:**
- Visit: https://googlechromelabs.github.io/chrome-for-testing/
- Download the version matching your Chrome
- Extract the `chromedriver` binary to this project directory

**Or use automated download (Linux/Mac):**
```bash
# For Linux 64-bit
wget https://chromedriver.storage.googleapis.com/LATEST_RELEASE -O /tmp/chromedriver_version
CHROMEDRIVER_VERSION=$(cat /tmp/chromedriver_version)
wget "https://chromedriver.storage.googleapis.com/${CHROMEDRIVER_VERSION}/chromedriver_linux64.zip"
unzip chromedriver_linux64.zip
chmod +x chromedriver
rm chromedriver_linux64.zip
```

### 2. Install PyInstaller

```bash
pip install pyinstaller
```

### 3. Build the Executable

**Option A: Use the provided Python build script (recommended)**
```bash
python build.py
```

**Option B: Use the bash build script**
```bash
chmod +x build_with_pyinstaller.sh
./build_with_pyinstaller.sh
```

**Option C: Manual build**
```bash
# Linux/Mac
pyinstaller --onefile \
    --name wikipedia_scraper \
    --add-binary "chromedriver:." \
    --hidden-import selenium \
    wikipedia_scraper.py

# Windows
pyinstaller --onefile ^
    --name wikipedia_scraper ^
    --add-binary "chromedriver.exe;." ^
    --hidden-import selenium ^
    wikipedia_scraper.py
```

### 4. Run the Executable

```bash
./dist/wikipedia_scraper
```

## How It Works

The updated script has a `get_chromedriver_path()` function that:

1. **Checks if running as PyInstaller bundle** - uses bundled ChromeDriver
2. **Checks for local chromedriver** - uses it if found in script directory
3. **Falls back to Selenium Manager** - for normal Python execution

This means the same script works in three scenarios:
- ✅ Regular Python execution (`python wikipedia_scraper.py`)
- ✅ With local ChromeDriver in same directory
- ✅ As PyInstaller bundled executable

## Deployment Considerations

When deploying the executable to another machine:

### Still Required:
- ✅ Chrome browser must be installed on target machine
- ✅ ChromeDriver is bundled in the executable

### NOT Required:
- ❌ Python installation
- ❌ pip packages
- ❌ Internet connection for ChromeDriver download

## File Structure After Build

```
scraper-test/
├── wikipedia_scraper.py          # Source code
├── chromedriver                   # ChromeDriver binary (local)
├── build/                         # Build artifacts (can delete)
├── dist/
│   └── wikipedia_scraper         # Your standalone executable ✨
└── wikipedia_scraper.spec        # PyInstaller spec file
```

## Troubleshooting

### "ChromeDriver not found in bundle"
- Make sure ChromeDriver was included with `--add-binary`
- Check the dist folder is not corrupted

### "Chrome not found"
- Chrome must still be installed on the machine running the executable
- Set Chrome binary path explicitly in options if needed:
  ```python
  chrome_options.binary_location = "/path/to/chrome"
  ```

### "Permission denied"
- Make ChromeDriver executable: `chmod +x chromedriver`
- Make sure the dist executable is executable: `chmod +x dist/wikipedia_scraper`

### Version mismatch errors
- Ensure ChromeDriver version matches Chrome browser version on target machine
- You may need different builds for different Chrome versions


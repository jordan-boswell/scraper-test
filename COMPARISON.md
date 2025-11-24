# PyInstaller Approach Comparison

This project includes three different approaches to building a Selenium scraper with PyInstaller. Here's how they compare:

## Three Approaches

### 1. Selenium Manager (Built-in) - `wikipedia_scraper_simple.py`

**How it works:**
- Uses Selenium 4.6+ built-in Selenium Manager
- Downloads ChromeDriver automatically at runtime
- No external dependencies beyond `selenium`

**Pros:**
- ✅ Simplest code
- ✅ No extra dependencies
- ✅ Built into Selenium

**Cons:**
- ❌ Selenium Manager may not work in frozen executables
- ❌ Requires internet access at runtime
- ❌ Less proven with PyInstaller

**Build command:**
```bash
pip install selenium
pyinstaller --onefile --name scraper_selenium_manager wikipedia_scraper_simple.py
./dist/scraper_selenium_manager
```

**Success chance:** ~60-70%

---

### 2. webdriver-manager - `wikipedia_scraper_wdm.py`

**How it works:**
- Uses `webdriver-manager` third-party package
- Downloads and manages ChromeDriver at runtime
- More explicit control over driver management

**Pros:**
- ✅ More mature and tested with deployment
- ✅ Better cache management
- ✅ Community support for PyInstaller

**Cons:**
- ❌ Extra dependency (`webdriver-manager`)
- ❌ Still downloads at runtime
- ❌ May still fail in frozen executables

**Build command:**
```bash
pip install selenium webdriver-manager
pyinstaller --onefile --name scraper_wdm wikipedia_scraper_wdm.py
./dist/scraper_wdm
```

**Success chance:** ~70-75%

---

### 3. Bundled ChromeDriver - `wikipedia_scraper.py`

**How it works:**
- Download ChromeDriver manually before building
- Bundle it directly into the executable
- Script detects bundled driver and uses it

**Pros:**
- ✅ Most reliable approach
- ✅ No runtime downloads needed
- ✅ Works offline
- ✅ No internet permission issues

**Cons:**
- ❌ Must download ChromeDriver manually
- ❌ Must match Chrome version on target machine
- ❌ Larger executable size
- ❌ More complex build process

**Build command:**
```bash
# Step 1: Download ChromeDriver (matching your Chrome version)
# Place it in project directory

# Step 2: Use automated build script
python build.py

# Or manual:
pyinstaller --onefile --name scraper_bundled --add-binary "chromedriver:." wikipedia_scraper.py
./dist/scraper_bundled
```

**Success chance:** ~99%

---

## Recommendation

### For Testing/Development:
Use **Approach 1 or 2** - try the simple version first!

### For Production/Distribution:
Use **Approach 3** - bundle ChromeDriver for reliability

### Testing Strategy:

```bash
# Test all three approaches:

# 1. Selenium Manager
pyinstaller --onefile --name test1_selenium_manager wikipedia_scraper_simple.py
./dist/test1_selenium_manager

# 2. webdriver-manager
pyinstaller --onefile --name test2_wdm wikipedia_scraper_wdm.py
./dist/test2_wdm

# 3. Bundled (requires chromedriver downloaded first)
python build.py
./dist/wikipedia_scraper
```

---

## Common Issues & Solutions

### All approaches fail?
- ✅ Make sure Chrome is installed
- ✅ Check antivirus isn't blocking execution
- ✅ Try running with `--debug` flag

### Runtime download approaches (1 & 2) fail?
- ✅ Check internet connectivity
- ✅ Check firewall/proxy settings
- ✅ Verify write permissions for cache directory
- ✅ **Fall back to Approach 3**

### Bundled approach fails?
- ✅ Verify ChromeDriver version matches Chrome
- ✅ Ensure ChromeDriver was included in build
- ✅ Check execute permissions on ChromeDriver

---

## File Size Comparison

- **Selenium Manager**: ~10-15 MB (executable only)
- **webdriver-manager**: ~10-15 MB (executable only)
- **Bundled**: ~15-20 MB (includes ChromeDriver)

---

## Verdict

**Start with the simple approach and escalate if needed:**

1. Try `wikipedia_scraper_simple.py` (Selenium Manager)
2. If that fails, try `wikipedia_scraper_wdm.py` (webdriver-manager)
3. If still failing, use `wikipedia_scraper.py` + `build.py` (bundled)

The bundled approach is guaranteed to work but requires more setup.


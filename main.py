import pyautogui
import psutil
import webbrowser
import time
import random

def is_browser_running(browser_name="chrome"):
    """Check if the specified browser is running."""
    for proc in psutil.process_iter(['name']):
        if browser_name.lower() in proc.info['name'].lower():
            return True
    return False

def bring_browser_to_focus():
    """Attempt to bring the browser window to focus."""
    print("Attempting to focus browser window...")
    # Simulate Alt+Tab to switch to the browser (assumes it's recent)
    pyautogui.hotkey('alt', 'tab')
    time.sleep(1)  # Wait for window to focus
    # Additional attempt to ensure browser is active
    pyautogui.hotkey('alt', 'tab')
    time.sleep(1)

def activate_browser_and_refresh(url, max_interval=240):
    """Check existing browser tabs for URL and refresh at random intervals, or open new browser."""
    pyautogui.FAILSAFE = True  # Move mouse to top-left to stop script
    pyautogui.PAUSE = 0.5  # Add small delay between pyautogui actions

    if not is_browser_running("chrome"):
        print("No browser running. Opening new browser...")
        webbrowser.open(url)
        time.sleep(5)  # Wait for browser to open
        while True:
            random_delay = random.uniform(1, max_interval)  # Random delay between 1 and 240 seconds
            print(f"Refreshing {url} after {random_delay:.2f} seconds...")
            pyautogui.hotkey('ctrl', 'r')  # Use Ctrl+R for reliable refresh
            time.sleep(random_delay)
    else:
        print("Browser is running. Attempting to find or open the URL...")
        bring_browser_to_focus()

        # Open a new tab and navigate to the URL
        print("Opening new tab...")
        pyautogui.hotkey('ctrl', 't')  # Open new tab
        time.sleep(1)
        print(f"Navigating to {url}...")
        pyautogui.write(url)
        pyautogui.press('enter')
        time.sleep(2)  # Wait for page to load

        while True:
            random_delay = random.uniform(1, max_interval)  # Random delay between 1 and 240 seconds
            print(f"Refreshing {url} after {random_delay:.2f} seconds...")
            pyautogui.hotkey('ctrl', 'r')  # Use Ctrl+R for reliable refresh
            time.sleep(random_delay)

if __name__ == "__main__":
    # Prompt user for the URL
    target_url = input("Please enter the URL to refresh (e.g., https://www.example.com/): ").strip()
    if not target_url.startswith(('http://', 'https://')):
        target_url = 'https://' + target_url  # Add https:// if not provided
    max_interval = 40  # 4 minutes in seconds 240
    try:
        activate_browser_and_refresh(target_url, max_interval)
    except KeyboardInterrupt:
        print("Script terminated by user.")
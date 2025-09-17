from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import os

def take_screenshot(url, save_path, wait_time=5, window_size="800,600"):
    """
    Takes a screenshot of the given URL and saves it to save_path.
    Returns True if successful, False otherwise.
    """
    options = Options()
    options.add_argument('--headless')
    options.add_argument(f'--window-size={window_size}')
    options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--ignore-certificate-errors')
    options.add_argument('--allow-insecure-localhost')
    options.add_argument('--disable-infobars')
    options.add_argument('--disable-notifications')
    options.add_argument('--disable-extensions')
    options.add_argument('--disable-popup-blocking')

    driver = None
    try:
        driver = webdriver.Chrome(options=options)
        driver.set_page_load_timeout(20)
        driver.get(url)
        try:
            WebDriverWait(driver, wait_time).until(
                EC.presence_of_element_located(("tag name", "body"))
            )
        except TimeoutException:
            pass
        driver.save_screenshot(save_path)
        return True
    except Exception as e:
        print(f"Error taking screenshot for {url}: {e}")
        return False
    finally:
        if driver:
            driver.quit()

# Example usage:
# take_screenshot("https://example.com", "example.png")
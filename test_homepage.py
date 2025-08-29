from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os, time

from pages.home_page import HomePage

def main():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    try:
        # Siteyi aç
        home = HomePage(driver).open_home()
        time.sleep(2)  # çok basit bekleme

        # Kontrol
        ok = home.is_opened()
        print("HOME PAGE OPENED:", ok)

        if not ok:
            os.makedirs("screenshots", exist_ok=True)
            driver.save_screenshot("screenshots/home_fail.png")

        assert ok, "Insider ana sayfası açılmadı."
    finally:
        driver.quit()

if __name__ == "__main__":
    main()

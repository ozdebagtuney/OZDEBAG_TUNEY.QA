from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time, os

from pages.home_page import HomePage
from pages.careers_page import CareersPage

def main():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    try:
        home = HomePage(driver).open_home()
        home.go_to_careers()
        time.sleep(2)  # basit bekleme

        ok_url = home.on_careers_url()
        print("CAREERS URL OK:", ok_url)

        careers = CareersPage(driver)
        ok_blocks = careers.blocks_visible()
        print("CAREERS BLOCKS VISIBLE:", ok_blocks)

        if not (ok_url and ok_blocks):
            os.makedirs("screenshots", exist_ok=True)
            driver.save_screenshot("screenshots/careers_fail.png")

        assert ok_url and ok_blocks, "Careers sayfası veya bloklar görünür değil."
    finally:
        driver.quit()

if __name__ == "__main__":
    main()

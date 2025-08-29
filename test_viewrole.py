from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os
from pages.jobs_page import JobsPage

def shot(d, name):
    os.makedirs("screenshots", exist_ok=True)
    d.save_screenshot(f"screenshots/{name}.png")

def main():
    d = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    d.maximize_window()
    try:
        jobs = JobsPage(d).open_positions().apply_filters("Istanbul, Turkiye", "Quality Assurance")
        ok = jobs.click_first_view_role_and_check_lever()
        print("VIEW ROLE REDIRECT:", ok)
    except Exception:
        shot(d, "view_role_failed")
        raise
    finally:
        d.quit()

if __name__ == "__main__":
    main()

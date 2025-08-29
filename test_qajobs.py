from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os, time

from pages.home_page import HomePage
from pages.careers_page import CareersPage
from pages.qa_page import QAPage
from pages.jobs_page import JobsPage

def shot(d, name):
    os.makedirs("screenshots", exist_ok=True)
    d.save_screenshot(f"screenshots/{name}.png")

def main():
    d = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    d.maximize_window()
    try:
        HomePage(d).open_home().go_to_careers()
        time.sleep(1)
        CareersPage(d).click_see_all_teams().click_quality_assurance()
        time.sleep(1)
        QAPage(d).click_see_all()
        time.sleep(1)
        JobsPage(d).apply_filters("Istanbul, Turkiye", "Quality Assurance")
        time.sleep(1)

        jobs = JobsPage(d)
        has_list = len(d.find_elements(*jobs.VIEW_ROLE)) > 0
        print("JOB LIST PRESENT:", has_list)
        if not has_list:
            shot(d, "job_list_not_found")
            raise AssertionError("Job list not found after filtering.")
    except Exception:
        shot(d, "qajobs_flow_failed")
        raise
    finally:
        d.quit()

if __name__ == "__main__":
    main()
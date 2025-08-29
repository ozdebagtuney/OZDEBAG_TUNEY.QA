from selenium.webdriver.common.by import By
from .base_page import BasePage
import os, time

class JobsPage(BasePage):
    LOC_TRIGGER = (By.XPATH, "//span[@id='select2-filter-by-location-container']/..")
    DEP_TRIGGER = (By.XPATH, "//span[@id='select2-filter-by-department-container']/..")
    SEARCH_INP = (By.CSS_SELECTOR, "input.select2-search__field")
    VIEW_ROLE  = (By.XPATH, "//a[contains(.,'View Role')]")

    def shot(self, name):
        os.makedirs("screenshots", exist_ok=True)
        self.driver.save_screenshot(f"screenshots/{name}.png")

    def open_positions(self):
        self.open("https://useinsider.com/careers/open-positions/")
        time.sleep(1.5)
        return self

    def accept_cookies(self):
        for xp in ["//*[@id='wt-cli-accept-all-btn']", "//button[contains(.,'Accept')]", "//button[contains(.,'Kabul')]"]:
            try:
                btn = self.driver.find_element(By.XPATH, xp)
                if btn.is_displayed():
                    btn.click()
                    break
            except:
                pass

    def apply_filters(self, location_text="Istanbul, Turkiye", dept_text="Quality Assurance"):
        self.accept_cookies()
        try:
            self.driver.find_element(*self.LOC_TRIGGER).click()
        except:
            self.driver.execute_script("arguments[0].click();", self.driver.find_element(*self.LOC_TRIGGER))
        time.sleep(0.3)
        self.driver.find_element(*self.SEARCH_INP).send_keys(location_text)
        self.driver.find_element(By.XPATH, f"//li[contains(@class,'select2-results__option')][normalize-space()='{location_text}']").click()
        time.sleep(0.6)
        try:
            self.driver.find_element(*self.DEP_TRIGGER).click()
        except:
            self.driver.execute_script("arguments[0].click();", self.driver.find_element(*self.DEP_TRIGGER))
        time.sleep(0.3)
        self.driver.find_element(*self.SEARCH_INP).send_keys(dept_text)
        self.driver.find_element(By.XPATH, f"//li[contains(@class,'select2-results__option')][contains(.,'{dept_text}')]").click()
        time.sleep(1.0)
        return self

    def click_first_view_role_and_check_lever(self):
        links = self.driver.find_elements(*self.VIEW_ROLE)
        if not links:
            self.shot("no_view_role")
            raise AssertionError("No View Role button.")
        before = self.driver.window_handles
        links[0].click()
        time.sleep(1.2)
        handles = self.driver.window_handles
        if len(handles) > len(before):
            self.driver.switch_to.window([h for h in handles if h not in before][0])
        if "lever.co" not in self.driver.current_url.lower():
            self.shot("not_on_lever")
            raise AssertionError("Not redirected to Lever.")
        return True

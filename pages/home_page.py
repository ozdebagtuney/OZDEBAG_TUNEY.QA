from selenium.webdriver.common.by import By
from .base_page import BasePage

class HomePage(BasePage):
    URL = "https://useinsider.com/"

    COMPANY_MENU = (By.XPATH, "//a[contains(@class,'dropdown-toggle') and contains(.,'Company')]")
    CAREERS_LINK = (By.XPATH, "//a[contains(@href,'/careers/') and contains(.,'Careers')]")

    def open_home(self):
        return self.open(self.URL)

    def is_opened(self):
        return self.title_contains("Insider") or ("useinsider.com" in self.driver.current_url)

    def go_to_careers(self):
        self.hover(self.COMPANY_MENU)
        self.clickable(self.CAREERS_LINK).click()
        return self

    def on_careers_url(self):
        return "/careers/" in (self.driver.current_url or "")

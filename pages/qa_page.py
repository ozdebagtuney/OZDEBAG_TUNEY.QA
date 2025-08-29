from selenium.webdriver.common.by import By
from .base_page import BasePage

class QAPage(BasePage):
    URL = "https://useinsider.com/careers/quality-assurance/"
    SEE_ALL_QA_JOBS = (By.XPATH, "//a[contains(.,'See all QA jobs')]")

    def open_qa(self):
        return self.open(self.URL)

    def click_see_all(self):
        self.clickable(self.SEE_ALL_QA_JOBS).click()
        return self

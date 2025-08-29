from selenium.webdriver.common.by import By
from .base_page import BasePage
import time

class CareersPage(BasePage):
    LOCATIONS_HDR = (By.XPATH, "//*[self::h2 or self::h3][contains(normalize-space(),'Our Locations') or contains(normalize-space(),'Locations')]")
    TEAMS_HDR     = (By.XPATH, "//*[self::h2 or self::h3][contains(normalize-space(),'Find your calling') or contains(normalize-space(),'Teams')]")
    LIFE_HDR      = (By.XPATH, "//*[self::h2 or self::h3][contains(normalize-space(),'Life at Insider')]")

    SEE_ALL_TEAMS = (By.XPATH, "//a[contains(@class,'loadmore')][contains(.,'See all teams')]")
    QA_LINK       = (By.XPATH, "//a[contains(@href,'/careers/quality-assurance') or .//h3[normalize-space()='Quality Assurance']]")

    def blocks_visible(self):
        self.visible(self.LOCATIONS_HDR)
        self.visible(self.TEAMS_HDR)
        self.visible(self.LIFE_HDR)
        return True

    def _accept_cookies(self):
        for xp in ["//*[@id='wt-cli-accept-all-btn']",
                   "//button[contains(.,'Accept')]",
                   "//button[contains(.,'Kabul')]"]:
            try:
                btn = self.driver.find_element(By.XPATH, xp)
                if btn.is_displayed():
                    btn.click()
                    break
            except:
                pass

    def _scroll_and_click(self, locator):
        el = self.visible(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
        time.sleep(0.3)
        try:
            el.click()
        except:
            self.driver.execute_script("arguments[0].click();", el)
        time.sleep(1)

    def click_see_all_teams(self):
        self._accept_cookies()
        self._scroll_and_click(self.SEE_ALL_TEAMS)
        return self

    def click_quality_assurance(self):
        self._scroll_and_click(self.QA_LINK)
        return self
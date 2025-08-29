from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self, url):
        self.driver.get(url)
        return self

    def title_contains(self, text):
        try:
            self.wait.until(EC.title_contains(text))
            return True
        except:
            return False

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def hover(self, locator):
        el = self.visible(locator)
        ActionChains(self.driver).move_to_element(el).perform()

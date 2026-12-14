from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CalculatorPage:

    URL = "https://zub.formake.ru/"

    _INPUT_A = (By.CSS_SELECTOR, "input[ng-model='a']")
    _INPUT_B = (By.CSS_SELECTOR, "input[ng-model='b']")
    _SELECT_OPERATION = (By.CSS_SELECTOR, "select[ng-model='operation']")
    _RESULT_DIV = (By.CSS_SELECTOR, ".result")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)
        wait = WebDriverWait(self.driver, 15)
        wait.until(EC.presence_of_element_located(self._INPUT_A))

    def enter_first_number(self, value):
        el = self.driver.find_element(*self._INPUT_A)
        el.clear()
        el.send_keys(str(value))

    def enter_second_number(self, value):
        el = self.driver.find_element(*self._INPUT_B)
        el.clear()
        el.send_keys(str(value))

    def select_operation(self, op: str):
        select_el = self.driver.find_element(*self._SELECT_OPERATION)
        Select(select_el).select_by_visible_text(op)

    def get_result(self) -> str:
        return self.driver.find_element(*self._RESULT_DIV).text

    def wait_for_result(self, expected_text: str, timeout: int = 5) -> str:
        wait = WebDriverWait(self.driver, timeout)
        wait.until(EC.text_to_be_present_in_element(self._RESULT_DIV, expected_text))
        return self.get_result()
import unittest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from pages.calculator_page import CalculatorPage


class TestCalculator(unittest.TestCase):

    def setUp(self):
        chrome_options = Options()
        #chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")

        service = Service(executable_path=r"G:\Koshka\PTPM-VKI\chromedriver.exe")
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        self.driver.implicitly_wait(5)
        self.page = CalculatorPage(self.driver)
        self.page.open()

    def tearDown(self):
        self.driver.quit()

    def test_addition(self):
        self.page.enter_first_number(7)
        self.page.enter_second_number(8)
        self.page.select_operation("+")

        expected = "7 + 8 = 15"
        actual = self.page.wait_for_result(expected)
        self.assertEqual(actual, expected)

    def test_subtraction(self):
        self.page.enter_first_number(20)
        self.page.enter_second_number(4)
        self.page.select_operation("-")

        expected = "20 - 4 = 16"
        actual = self.page.wait_for_result(expected)
        self.assertEqual(actual, expected)

    def test_multiplication(self):
        self.page.enter_first_number(6)
        self.page.enter_second_number(3)
        self.page.select_operation("*")

        expected = "6 * 3 = 18"
        actual = self.page.wait_for_result(expected)
        self.assertEqual(actual, expected)

    def test_division(self):
        self.page.enter_first_number(15)
        self.page.enter_second_number(3)
        self.page.select_operation("/")

        expected = "15 / 3 = 5"
        actual = self.page.wait_for_result(expected)
        self.assertEqual(actual, expected)

    def test_division_by_zero(self):
        self.page.enter_first_number(9)
        self.page.enter_second_number(0)
        self.page.select_operation("/")

        expected = "9 / 0 = null"
        actual = self.page.wait_for_result(expected)
        self.assertEqual(actual, expected)

    def test_negative_numbers(self):
        self.page.enter_first_number(-4)
        self.page.enter_second_number(7)
        self.page.select_operation("+")

        expected = "-4 + 7 = 3"
        actual = self.page.wait_for_result(expected)
        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
from html.parser import commentclose

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

import data
from helpers import retrieve_phone_code
import time

class UrbanRoutesPage:

        # Aqui vão os parâmetros "De" e "Para".

        from_field = (By.ID, 'from')
        to_field = (By.ID, 'to')

        # Selecionar tarifa e chamar taxi
        taxi_option_locator = (By.XPATH, '//button[contains(text(),"Chamar")]')
        comfort_icon_locator = (By.XPATH, '//img[@src="/static/media/kids.075fd8d4.svg"]')
        comfort_active = (By.XPATH, '//*[@id="root"]/div/div[3]/div[3]/div[2]/div[1]/div[5]')
        # TELEFONE
        ADD_PHONE = (By.CLASS_NAME, "np-button")
        PHONE_FIELD = (By.ID, "phone")
        NEXT_BUTTON = (By.XPATH, '//*[@id="root"]/div/div[1]/div[2]/div[1]/form/div[2]/button')
        CODE_FIELD = (By.XPATH, '//*[@id="code"]')
        CONFIRM_BUTTON = (By.XPATH, '//*[@id="root"]/div/div[1]/div[2]/div[2]/form/div[2]/button[1]')
        NUMBER_FINISH = (By.CSS_SELECTOR, '.np-text')

        # CARTÃO
        ADD_PAYMENT_METHOD = (By.CSS_SELECTOR, '.pp-button.filled')
        ADD_CARD = (By.CSS_SELECTOR, '.pp-plus')
        NUMBER_CARD = (By.ID, 'number')
        CODE_CARD = (By.CSS_SELECTOR, 'input.card-input#code')
        ADD_FINISH_CARD = (By.XPATH, '//button[contains(text(),"Adicionar")]')
        CLOSE_BUTTON_CARD = (By.CSS_SELECTOR, '.payment-picker.open .close-button')
        CONFIRM_CARD = (By.CSS_SELECTOR, '.pp-value-text')

        # COMENTÁRIO
        COMMENT_FIELD = (By.ID, "comment")

        # COBERTOR
        BLANKET_OPTION = (By.XPATH, "//div[contains(text(), 'Cobertor e lençóis')]/following-sibling::div[1]/div/span")
        BLANKET_OPTION_INPUT = (By.XPATH, "//div[contains(text(), 'Cobertor e lençóis')]/following-sibling::div[1]/div/input")

        # SORVETE
        ICE_CREAM_PLUS = (By.XPATH, '//*[@id="root"]/div/div[3]/div[3]/div[2]/div[2]/div[4]/div[2]/div[3]/div/div[1]')

        ORDER_BUTTON = (By.XPATH, '//*[@id="root"]/div/div[3]/div[4]/button')
        SEARCH_MODAL = (By.XPATH, '//*[@id="root"]/div/div[5]')

        def __init__(self, driver):
            self.driver = driver
            self.wait = WebDriverWait(driver, 10)

        # Métodos em POM

        def _find(self, locator):
            return self.wait.until(
                    EC.visibility_of_element_located(locator)
            )
        def _click(self, locator):
                self.wait.until(
                        EC.element_to_be_clickable(locator)
                ).click()

        def _type(self, locator, text):
                element = self._find(locator)
                element.clear()
                element.send_keys(text)

        # Endereços

        def _get_text(self, locator):
                return self._find(locator).text

        def _get_value(self, locator):
                return self._find(locator).get_attribute('value')

        def enter_locations(self, from_text, to_text):
                self._type(self.from_field, from_text)
                self._type(self.to_field, to_text)

        def get_from_location(self):
                return self._get_value(self.from_field)

        def get_to_location(self):
                return self._get_value(self.to_field)

        # Função para chamar o táxi.
        def click_taxi_option(self):
                self.driver.find_element(*self.taxi_option_locator).click()

        def click_comfort_icon(self):
                self.driver.find_element(*self.comfort_icon_locator).click()

        def click_comfort_active(self):
                try:
                        active_button = WebDriverWait(self.driver, 10).until(
                                EC.visibility_of_element_located(self.comfort_active))
                        return "active" in active_button.get_attribute("class")
                except:
                        return False

        def fill_phone_number(self, phone):
                self.driver.find_element(*self.ADD_PHONE).click()
                self.driver.find_element(*self.PHONE_FIELD).send_keys(phone)
                self.driver.find_element(*self.NEXT_BUTTON).click()


                code = retrieve_phone_code(self.driver)
                code_input = WebDriverWait(self.driver, 10).until(
                        EC.visibility_of_element_located(self.CODE_FIELD)
                )
                code_input.clear()
                code_input.send_keys(code)
                self.driver.find_element(*self.CONFIRM_BUTTON).click()



        def fill_phone_code(self):
                number = WebDriverWait(self.driver, 10).until(
                        EC.visibility_of_element_located(self.NUMBER_FINISH)
                )
                return number.text

        def fill_card(self, number, code):
                self.driver.find_element(*self.ADD_PAYMENT_METHOD).click()
                time.sleep(1)
                self.driver.find_element(*self.ADD_CARD).click()
                time.sleep(1)
                self.driver.find_element(*self.NUMBER_CARD).send_keys(number)
                time.sleep(1)
                self.driver.find_element(*self.CODE_CARD).send_keys(code)
                time.sleep(1)
                self.driver.find_element(*self.ADD_FINISH_CARD).click()
                self.driver.find_element(*self.CLOSE_BUTTON_CARD).click()

        def add_card_confirm(self):
                return self.driver.find_element(*self.CONFIRM_CARD).text


        def comment_for_driver(self, text):
                self._type(self.COMMENT_FIELD, text)

        def get_driver_comment(self):
                return self._get_value(self.COMMENT_FIELD)

        def order_blanket_and_handkerchiefs(self):
                self._click(self.BLANKET_OPTION)

        def is_blanket_and_handkerchiefs_selected(self):
                return self.driver.find_element(*self.BLANKET_OPTION_INPUT).is_selected()

        def add_ice_cream(self, amount: int):
                option_add_controls = self.driver.find_elements(*self.add_enumerable_option)
                self.driver.execute_script("arguments[0].scrollIntoView();", option_add_controls[0])
                for count in range(amount):
                        option_add_controls[0].click()

        def get_amount_of_ice_cream(self):
                return int(self.driver.find_elements(*self.amount_of_enumerable_option)[0].text)

        def car_search_model_appears(self):
                self._click(self.ORDER_BUTTON)
                return self.wait.until(EC.visibility_of_element_located(self.SEARCH_MODAL))






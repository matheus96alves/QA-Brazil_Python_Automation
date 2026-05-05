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

        # CARTÃO
        ADD_CARD_BUTTON = (By.CLASS_NAME, "pp-plus-container")
        CARD_NUMBER = (By.ID, "number")
        CARD_CODE = (By.XPATH, '//*[@id="code"]')
        ADD_BUTTON = (By.XPATH, '//*[@id="root"]/div/div[2]/div[2]/div[2]/form/div[3]/button[1]')

        # COMENTÁRIO
        COMMENT_FIELD = (By.ID, "comment")

        # COBERTOR
        BLANKET_OPTION = (By.XPATH, '//*[@id="root"]/div/div[3]/div[3]/div[2]/div[2]/div[4]/div[2]/div[1]/div/div[2]/div/span')

        # SORVETE
        ICE_CREAM_PLUS = (By.XPATH, '//*[@id="root"]/div/div[3]/div[3]/div[2]/div[2]/div[4]/div[2]/div[3]/div/div[2]/div[1]/div)')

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

        def fill_phone_number(self):
                self._click(self.ADD_PHONE)
                self._type(self.PHONE_FIELD, data.PHONE_NUMBER)


        def fill_phone_code(self):
                self._click(self.NEXT_BUTTON)
                code = retrieve_phone_code(self.driver)
                self._type(self.CODE_FIELD, code)
                self._click(self.CONFIRM_BUTTON)

        def fill_card(self, number, code):
                self._click(self.ADD_CARD_BUTTON)
                self._type(self.CARD_NUMBER, number)
                self._type(self.CARD_CODE, code)
                self._click(self.ADD_BUTTON)

        def comment_for_driver(self):
                self._type(self.COMMENT_FIELD, text)

        def order_blanket_and_handkerchiefs(self):
                self._click(self.BLANKET_OPTION)

        def order_2_ice_creams(self):
                btn = self.wait.until(EC.element_to_be_clickable(self.ICE_CREAM_PLUS))
                self.driver.execute_script("arguments[0].scrollIntoView(true);", btn)
                btn.click()

        def car_search_model_appears(self):
                self._click(self.ORDER_BUTTON)
                return self.wait.until(EC.visibility_of_element_located(self.SEARCH_MODAL))






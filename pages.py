from html.parser import commentclose

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
#from helpers import retrieve_phone_code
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
        PHONE_FIELD = (By.ID, "phone")
        NEXT_BUTTON = (By.XPATH, '//button[contains(text(),"Próximo")]')
        CODE_FIELD = (By.ID, "code")
        CONFIRM_BUTTON = (By.XPATH, '//button[contains(text(),"Confirmar")]')

        # CARTÃO
        ADD_CARD_BUTTON = (By.XPATH, '//button[contains(text(),"Adicionar cartão")]')
        CARD_NUMBER = (By.ID, "number")
        CARD_CODE = (By.ID, "code")
        ADD_BUTTON = (By.XPATH, '//button[contains(text(),"Adicionar")]')

        # COMENTÁRIO
        COMMENT_FIELD = (By.ID, "comment")

        # COBERTOR
        BLANKET_OPTION = (By.XPATH, '//span[contains(text(),"Cobertor")]')

        # SORVETE
        ICE_CREAM_PLUS = (By.XPATH, '//div[contains(@class,"counter-plus")]')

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
import data
import helpers

from pages import UrbanRoutesPage
from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class TestUrbanRoutes:
    @classmethod
    def setup_class(cls):
        from selenium.webdriver import DesiredCapabilities
        capabilities = DesiredCapabilities.CHROME
        capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
        cls.driver = Chrome()
        cls.driver.implicitly_wait(10)
        if helpers.is_url_reachable(data.URBAN_ROUTES_URL):
            print("Conectado ao servidor Urban Routes")
        else:
            print("Não foi possível conectar ao Urban Routes. Verifique se o servidor está ligado e ainda em execução.")



    def test_set_route(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        routes_page = UrbanRoutesPage(self.driver)
        #preencher os campos DE e PARA
        routes_page.enter_locations("East 2nd Street, 601", "1300 1st St")
        assert routes_page.get_from_location() == data.ADDRESS_FROM
        assert routes_page.get_to_location() == data.ADDRESS_TO

    def test_select_plan(self):
        # 1 - abrir a página do Urban Routes
        self.driver.get(data.URBAN_ROUTES_URL)
        routes_page = UrbanRoutesPage(self.driver)
        # 2 - Inserir endereços DE e PARA
        routes_page.enter_locations(data.ADDRESS_FROM, data.ADDRESS_TO)
        # 3 - Clicar botão Chamar um táxi
        routes_page.click_taxi_option()
        # 4 - Selecionar tarifa Comfort
        routes_page.click_comfort_icon()
        # 5 - conferir se a tarifa Comfort foi selecionada
        assert routes_page.click_comfort_active()

    
    def test_fill_phone_number(self):
        # 1 - abrir a página do Urban Routes
        self.driver.get(data.URBAN_ROUTES_URL)
        routes_page = UrbanRoutesPage(self.driver)
        # 2 - Inserir endereços DE e PARA
        routes_page.enter_locations(data.ADDRESS_FROM, data.ADDRESS_TO)
        # 3 - Clicar botão Chamar um táxi
        routes_page.click_taxi_option()
        # 4 - Selecionar tarifa Comfort
        routes_page.click_comfort_icon()
        # 5 - Preencher número de telefone
        routes_page.fill_phone_number(data.PHONE_NUMBER)
        # 6 - Verificar se o telefone foi inserido
        assert routes_page.fill_phone_code() == data.PHONE_NUMBER
        time.sleep(10)


    def test_fill_card(self):
        # 1 - abrir a página do Urban Routes
        self.driver.get(data.URBAN_ROUTES_URL)
        routes_page = UrbanRoutesPage(self.driver)
        # 2 - Inserir endereços DE e PARA
        routes_page.enter_locations(data.ADDRESS_FROM, data.ADDRESS_TO)
        # 3 - Clicar botão Chamar um táxi
        routes_page.click_taxi_option()
        # 4 - Selecionar tarifa Comfort
        routes_page.click_comfort_icon()
        # 5 - Preencher número de telefone
        routes_page.fill_phone_number(data.PHONE_NUMBER)
        # 6 - Clicar no botão do cartão
        routes_page.fill_card()
        # 7 - Preencher o número e o código do cartão
        routes_page.fill_card(data.CARD_NUMBER, data.CARD_CODE)
        # 7 - Verificar se o código do cartão está inserido
    
    def test_comment_for_driver(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.enter_locations(data.ADDRESS_FROM, data.ADDRESS_TO)
        routes_page.click_taxi_option()
        routes_page.click_comfort_icon()
        routes_page.fill_phone_number()
        routes_page.fill_card(data.CARD_NUMBER, data.CARD_CODE)
        routes_page.comment_for_driver(data.COMMENT_FIELD)
    
    def test_order_blanket_and_handkerchiefs(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.enter_locations(data.ADDRESS_FROM, data.ADDRESS_TO)
        routes_page.click_taxi_option()
        routes_page.click_comfort_icon()
        routes_page.fill_phone_number()
        routes_page.fill_card(data.CARD_NUMBER, data.CARD_CODE)
        routes_page.comment_for_driver(data.COMMENT_FIELD)
        routes_page.order_blanket_and_handkerchiefs()
    
    def test_order_2_ice_creams(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.enter_locations(data.ADDRESS_FROM, data.ADDRESS_TO)
        routes_page.click_taxi_option()
        routes_page.click_comfort_icon()
        routes_page.fill_phone_number()
        routes_page.fill_card(data.CARD_NUMBER, data.CARD_CODE)
        routes_page.comment_for_driver(data.COMMENT_FIELD)
        routes_page.order_blanket_and_handkerchiefs()
        order_ice_cream = 2
        for count in range(order_ice_cream):
            routes_page.click_taxi_option()
            routes_page.click_comfort_icon()
            for _ in range(2):
                routes_page.order_2_ice_creams()
    
    def test_car_search_model_appears(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.enter_locations(data.ADDRESS_FROM, data.ADDRESS_TO)
        routes_page.click_taxi_option()
        routes_page.click_comfort_icon()
        routes_page.fill_phone_number()
        routes_page.fill_card(data.CARD_NUMBER, data.CARD_CODE)
        routes_page.comment_for_driver(data.COMMENT_FIELD)
        routes_page.order_blanket_and_handkerchiefs()
        order_ice_cream = 2
        for count in range(order_ice_cream):
            routes_page.click_taxi_option()
            routes_page.click_comfort_icon()
            for _ in range(2):
                routes_page.order_2_ice_creams()
        assert routes_page.car_search_model_appears()

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
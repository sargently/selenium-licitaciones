"""Clase base del Page Object Model: esperas robustas y lectura de mensajes."""
from selenium.common.exceptions import StaleElementReferenceException, WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url

    def abrir(self, ruta):
        self.driver.get(f"{self.base_url}{ruta}")

    def escribir(self, id_campo, valor):
        el = self.driver.find_element(By.ID, id_campo)
        el.clear()
        el.send_keys(str(valor))

    def click_y_esperar(self, elemento):
        """Clic + espera a que la página recargue (evita condiciones de carrera)."""
        elemento.click()

        def recargo(_):
            try:
                elemento.is_enabled()
                return False
            except (StaleElementReferenceException, WebDriverException):
                return True

        WebDriverWait(self.driver, 10).until(recargo)
        WebDriverWait(self.driver, 10).until(
            lambda d: d.execute_script("return document.readyState") == "complete")

    def mensajes(self, tipo):
        """Texto de los mensajes flash ('ok' o 'error')."""
        return " | ".join(e.text for e in self.driver.find_elements(By.CSS_SELECTOR, f"[data-msg='{tipo}']"))

    @property
    def url(self):
        return self.driver.current_url

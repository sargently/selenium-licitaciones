from selenium.webdriver.common.by import By

from .base_page import BasePage

USUARIO, CLAVE = "admin", "Admin123*"


class LoginPage(BasePage):
    def abrir_login(self):
        self.abrir("/login")
        return self

    def iniciar_sesion(self, usuario=USUARIO, clave=CLAVE):
        self.abrir_login()
        self.escribir("usuario", usuario)
        self.escribir("clave", clave)
        self.click_y_esperar(self.driver.find_element(By.ID, "btn-login"))
        return self

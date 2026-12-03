from selenium.webdriver.common.by import By

from .base_page import BasePage


class LicitacionesPage(BasePage):
    def abrir_listado(self):
        self.abrir("/licitaciones")
        return self

    def filas(self):
        return self.driver.find_elements(By.CSS_SELECTOR, "#tabla-licitaciones tbody tr[data-codigo]")

    def codigos(self):
        return [f.get_attribute("data-codigo") for f in self.filas()]

    def fila(self, codigo):
        return self.driver.find_element(By.CSS_SELECTOR, f"tr[data-codigo='{codigo}']")

    def celda(self, codigo, clase):
        return self.fila(codigo).find_element(By.CSS_SELECTOR, f"td.{clase}").text

    def buscar(self, texto):
        self.abrir_listado()
        self.escribir("buscar", texto)
        self.click_y_esperar(self.driver.find_element(By.ID, "btn-buscar"))
        return self

    def editar(self, codigo):
        self.click_y_esperar(self.fila(codigo).find_element(By.CSS_SELECTOR, ".btn-editar"))

    def eliminar(self, codigo):
        self.click_y_esperar(self.fila(codigo).find_element(By.CSS_SELECTOR, ".btn-eliminar"))

    def cerrar_sesion(self):
        self.click_y_esperar(self.driver.find_element(By.ID, "btn-logout"))

    def texto_sin_resultados(self):
        return self.driver.find_element(By.ID, "sin-resultados").text

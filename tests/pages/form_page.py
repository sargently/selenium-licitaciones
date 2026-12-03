from datetime import date, timedelta

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from .base_page import BasePage


def fecha(dias=30):
    """Fecha relativa a hoy en formato AAAA-MM-DD."""
    return (date.today() + timedelta(days=dias)).isoformat()


VALIDA = dict(codigo="OFI-2026-001", institucion="Ministerio de Obras Públicas", rnc="401234567",
              ncf="B0100000001", monto="1000", fecha_limite=None)


class FormPage(BasePage):
    def nueva(self):
        self.abrir("/licitaciones/nueva")
        return self

    def llenar(self, **campos):
        datos = {**VALIDA, **campos}
        if datos["fecha_limite"] is None:
            datos["fecha_limite"] = fecha(30)
        for campo in ("codigo", "institucion", "rnc", "ncf", "monto", "fecha_limite"):
            self.escribir(campo, datos[campo])
        return self

    def guardar(self):
        self.click_y_esperar(self.driver.find_element(By.ID, "btn-guardar"))
        return self

    def registrar(self, **campos):
        return self.nueva().llenar(**campos).guardar()

    def reescribir(self, campo, valor):
        self.escribir(campo, valor)
        return self

    def elegir_estado(self, estado):
        Select(self.driver.find_element(By.ID, "estado")).select_by_visible_text(estado)
        return self

    def sigue_en_formulario(self):
        return bool(self.driver.find_elements(By.ID, "form-licitacion"))

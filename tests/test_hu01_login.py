"""HU-01: Inicio de sesión."""
import pytest
from selenium.webdriver.common.by import By

from pages.login_page import CLAVE, USUARIO, LoginPage


def test_hu01_login_camino_feliz(driver, base_url):
    pagina = LoginPage(driver, base_url).iniciar_sesion()
    assert "/licitaciones" in pagina.url
    assert "Licitaciones" in driver.find_element(By.TAG_NAME, "h2").text


def test_hu01_login_negativo_clave_incorrecta(driver, base_url):
    pagina = LoginPage(driver, base_url).iniciar_sesion(clave="incorrecta")
    assert "/login" in pagina.url
    assert "incorrectos" in pagina.mensajes("error")


@pytest.mark.parametrize("usuario,clave", [("", ""), (USUARIO, ""), ("a" * 500, "b" * 500)],
                         ids=["ambos_vacios", "clave_vacia", "500_caracteres"])
def test_hu01_login_limites(driver, base_url, usuario, clave):
    """Límites: campos vacíos y entradas extremadamente largas nunca dan acceso."""
    pagina = LoginPage(driver, base_url).iniciar_sesion(usuario, clave)
    assert "/login" in pagina.url
    assert "incorrectos" in pagina.mensajes("error")

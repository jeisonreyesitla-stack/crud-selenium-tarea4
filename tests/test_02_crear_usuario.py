# pruebas de crear usuario - historia de usuario HU2
import time
from selenium.webdriver.common.by import By
from conftest import URL_BASE


# camino feliz: crear usuario con todos los datos validos
def test_crear_usuario_camino_feliz(navegador):
    navegador.get(URL_BASE + "/index.html")
    navegador.find_element(By.ID, "nombre").send_keys("Carlos Perez")
    navegador.find_element(By.ID, "email").send_keys("carlos@test.com")
    navegador.find_element(By.ID, "password").send_keys("abc123")
    navegador.find_element(By.CSS_SELECTOR, "#formUsuario button").click()
    time.sleep(1)

    tabla = navegador.find_element(By.ID, "tablaUsuarios").text
    assert "Carlos Perez" in tabla


# prueba negativa: crear usuario sin email debe fallar
def test_crear_usuario_sin_email(navegador):
    navegador.get(URL_BASE + "/index.html")
    navegador.find_element(By.ID, "nombre").send_keys("Sin Email")
    navegador.find_element(By.ID, "password").send_keys("abc123")
    navegador.find_element(By.CSS_SELECTOR, "#formUsuario button").click()
    time.sleep(1)

    # el campo email es required, el navegador no deja enviar el form
    tabla = navegador.find_element(By.ID, "tablaUsuarios").text
    assert "Sin Email" not in tabla


# prueba de limites: nombre con un solo caracter debe poder crearse igual
def test_crear_usuario_nombre_corto(navegador):
    navegador.get(URL_BASE + "/index.html")
    navegador.find_element(By.ID, "nombre").send_keys("A")
    navegador.find_element(By.ID, "email").send_keys("a@test.com")
    navegador.find_element(By.ID, "password").send_keys("123")
    navegador.find_element(By.CSS_SELECTOR, "#formUsuario button").click()
    time.sleep(1)

    tabla = navegador.find_element(By.ID, "tablaUsuarios").text
    assert "a@test.com" in tabla

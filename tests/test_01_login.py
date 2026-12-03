# pruebas de login - historia de usuario HU1
import time
from selenium.webdriver.common.by import By
from conftest import URL_BASE


# camino feliz: login con datos correctos debe entrar
def test_login_camino_feliz(navegador):
    navegador.get(URL_BASE + "/index.html")
    navegador.find_element(By.ID, "nombre").send_keys("Usuario Prueba")
    navegador.find_element(By.ID, "email").send_keys("prueba@test.com")
    navegador.find_element(By.ID, "password").send_keys("clave123")
    navegador.find_element(By.CSS_SELECTOR, "#formUsuario button").click()
    time.sleep(1)

    navegador.get(URL_BASE + "/login.html")
    navegador.find_element(By.ID, "emailLogin").send_keys("prueba@test.com")
    navegador.find_element(By.ID, "passwordLogin").send_keys("clave123")
    navegador.find_element(By.CSS_SELECTOR, "#formLogin button").click()
    time.sleep(1)

    # si el login funciono, nos manda a index.html
    assert "index.html" in navegador.current_url


# prueba negativa: password incorrecta no debe dejar entrar
def test_login_password_incorrecta(navegador):
    navegador.get(URL_BASE + "/login.html")
    navegador.find_element(By.ID, "emailLogin").send_keys("prueba@test.com")
    navegador.find_element(By.ID, "passwordLogin").send_keys("claveMala")
    navegador.find_element(By.CSS_SELECTOR, "#formLogin button").click()
    time.sleep(1)

    mensaje = navegador.find_element(By.ID, "mensajeLogin").text
    assert "incorrectos" in mensaje
    assert "login.html" in navegador.current_url


# prueba de limites: campos vacios no deben mandar la peticion
def test_login_campos_vacios(navegador):
    navegador.get(URL_BASE + "/login.html")
    navegador.find_element(By.CSS_SELECTOR, "#formLogin button").click()
    time.sleep(1)

    # el formulario tiene required, entonces no deberia moverse de la pagina
    assert "login.html" in navegador.current_url

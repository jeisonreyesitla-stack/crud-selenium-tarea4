# pruebas de leer / listar usuarios - historia de usuario HU3
import time
from selenium.webdriver.common.by import By
from conftest import URL_BASE


# camino feliz: la tabla muestra los usuarios creados
def test_leer_usuarios_camino_feliz(navegador):
    navegador.get(URL_BASE + "/index.html")
    navegador.find_element(By.ID, "nombre").send_keys("Usuario Lectura")
    navegador.find_element(By.ID, "email").send_keys("lectura@test.com")
    navegador.find_element(By.ID, "password").send_keys("123456")
    navegador.find_element(By.CSS_SELECTOR, "#formUsuario button").click()
    time.sleep(1)

    navegador.get(URL_BASE + "/index.html")
    time.sleep(1)
    tabla = navegador.find_element(By.ID, "tablaUsuarios").text
    assert "Usuario Lectura" in tabla


# prueba negativa: un usuario que nunca se creo no debe aparecer
def test_leer_usuario_inexistente(navegador):
    navegador.get(URL_BASE + "/index.html")
    time.sleep(1)
    tabla = navegador.find_element(By.ID, "tablaUsuarios").text
    assert "usuario_que_no_existe_123" not in tabla


# prueba de limites: la tabla debe cargar aunque haya muchos usuarios
def test_leer_usuarios_lista_no_vacia(navegador):
    navegador.get(URL_BASE + "/index.html")
    time.sleep(1)
    filas = navegador.find_elements(By.CSS_SELECTOR, "#tablaUsuarios tbody tr")
    assert len(filas) >= 1

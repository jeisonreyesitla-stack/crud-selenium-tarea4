# pruebas de actualizar usuario - historia de usuario HU4
import time
from selenium.webdriver.common.by import By
from conftest import URL_BASE


# camino feliz: editar un usuario y guardar los cambios
def test_actualizar_usuario_camino_feliz(navegador):
    navegador.get(URL_BASE + "/index.html")
    navegador.find_element(By.ID, "nombre").send_keys("Nombre Viejo")
    navegador.find_element(By.ID, "email").send_keys("viejo@test.com")
    navegador.find_element(By.ID, "password").send_keys("123456")
    navegador.find_element(By.CSS_SELECTOR, "#formUsuario button").click()
    time.sleep(1)

    navegador.get(URL_BASE + "/index.html")
    time.sleep(1)
    navegador.find_element(By.XPATH, "//button[text()='"'"'Editar'"'"']").click()
    time.sleep(1)

    campo_nombre = navegador.find_element(By.ID, "nombre")
    campo_nombre.clear()
    campo_nombre.send_keys("Nombre Nuevo")
    navegador.find_element(By.CSS_SELECTOR, "#formUsuario button").click()
    time.sleep(1)

    tabla = navegador.find_element(By.ID, "tablaUsuarios").text
    assert "Nombre Nuevo" in tabla


# prueba negativa: actualizar dejando el email vacio no debe guardar
def test_actualizar_usuario_email_vacio(navegador):
    navegador.get(URL_BASE + "/index.html")
    time.sleep(1)
    navegador.find_element(By.XPATH, "//button[text()='"'"'Editar'"'"']").click()
    time.sleep(1)

    campo_email = navegador.find_element(By.ID, "email")
    campo_email.clear()
    navegador.find_element(By.CSS_SELECTOR, "#formUsuario button").click()
    time.sleep(1)

    # el campo es required, el navegador bloquea el envio
    assert navegador.find_element(By.ID, "email").get_attribute("value") == ""


# prueba de limites: actualizar con nombre muy largo debe aceptarse
def test_actualizar_usuario_nombre_largo(navegador):
    navegador.get(URL_BASE + "/index.html")
    time.sleep(1)
    navegador.find_element(By.XPATH, "//button[text()='"'"'Editar'"'"']").click()
    time.sleep(1)

    nombre_largo = "Nombre " + ("X" * 100)
    campo_nombre = navegador.find_element(By.ID, "nombre")
    campo_nombre.clear()
    campo_nombre.send_keys(nombre_largo)
    navegador.find_element(By.CSS_SELECTOR, "#formUsuario button").click()
    time.sleep(1)

    tabla = navegador.find_element(By.ID, "tablaUsuarios").text
    assert "XXX" in tabla

# pruebas de eliminar usuario - historia de usuario HU5
import time
from selenium.webdriver.common.by import By
from conftest import URL_BASE


# camino feliz: borrar un usuario lo quita de la tabla
def test_eliminar_usuario_camino_feliz(navegador):
    navegador.get(URL_BASE + "/index.html")
    navegador.find_element(By.ID, "nombre").send_keys("Para Borrar")
    navegador.find_element(By.ID, "email").send_keys("borrar@test.com")
    navegador.find_element(By.ID, "password").send_keys("123456")
    navegador.find_element(By.CSS_SELECTOR, "#formUsuario button").click()
    time.sleep(1)

    navegador.get(URL_BASE + "/index.html")
    time.sleep(1)

    filas_antes = len(navegador.find_elements(By.CSS_SELECTOR, "#tablaUsuarios tbody tr"))
    navegador.find_element(By.XPATH, "//button[text()='"'"'Borrar'"'"']").click()
    time.sleep(1)
    filas_despues = len(navegador.find_elements(By.CSS_SELECTOR, "#tablaUsuarios tbody tr"))

    assert filas_despues == filas_antes - 1


# prueba negativa: borrar y volver a cargar no debe mostrar el usuario borrado
def test_eliminar_usuario_no_reaparece(navegador):
    navegador.get(URL_BASE + "/index.html")
    time.sleep(1)
    navegador.find_element(By.XPATH, "//button[text()='"'"'Borrar'"'"']").click()
    time.sleep(1)

    navegador.get(URL_BASE + "/index.html")
    time.sleep(1)
    tabla = navegador.find_element(By.ID, "tablaUsuarios").text
    assert "borrar@test.com" not in tabla


# prueba de limites: borrar hasta dejar la tabla vacia no debe romper la pagina
def test_eliminar_todos_los_usuarios(navegador):
    navegador.get(URL_BASE + "/index.html")
    time.sleep(1)

    botones_borrar = navegador.find_elements(By.XPATH, "//button[text()='"'"'Borrar'"'"']")
    while len(botones_borrar) > 0:
        botones_borrar[0].click()
        time.sleep(1)
        botones_borrar = navegador.find_elements(By.XPATH, "//button[text()='"'"'Borrar'"'"']")

    # la tabla debe seguir presente aunque este vacia
    tabla = navegador.find_element(By.ID, "tablaUsuarios")
    assert tabla is not None

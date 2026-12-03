# configuracion compartida de las pruebas
import pytest
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

URL_BASE = "http://localhost:3000"
CARPETA_CAPTURAS = os.path.join(os.path.dirname(__file__), "..", "capturas")
RUTA_CHROMEDRIVER = os.path.join(os.path.dirname(__file__), "..", "driver", "chromedriver.exe")


# crea el navegador antes de cada prueba y lo cierra despues
@pytest.fixture
def navegador():
    opciones = Options()
    opciones.add_argument("--start-maximized")
    servicio = Service(executable_path=RUTA_CHROMEDRIVER)
    driver = webdriver.Chrome(service=servicio, options=opciones)
    yield driver
    driver.quit()


# toma una captura de pantalla automatica cuando termina cada prueba
@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    resultado = yield
    reporte = resultado.get_result()

    if reporte.when == "call":
        navegador_fixture = item.funcargs.get("navegador")
        if navegador_fixture:
            if not os.path.exists(CARPETA_CAPTURAS):
                os.makedirs(CARPETA_CAPTURAS)
            nombre_archivo = item.name + ".png"
            ruta_captura = os.path.join(CARPETA_CAPTURAS, nombre_archivo)
            navegador_fixture.save_screenshot(ruta_captura)
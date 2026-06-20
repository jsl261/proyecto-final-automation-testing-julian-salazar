import pytest
import logging
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os

# 1. Configuración de Logging
# Esto permite que veas mensajes en consola durante la ejecución
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("execution.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# 2. Fixture para el Driver de Selenium
@pytest.fixture(scope="function")
def driver():
    logger.info("Inicializando el navegador...")
    options = webdriver.ChromeOptions()
    # Opciones para ejecución más estable
    options.add_argument("--start-maximized")
    
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    driver.implicitly_wait(10)
    
    yield driver
    
    logger.info("Cerrando el navegador.")
    driver.quit()

# 3. Hook para capturar pantalla y loguear resultados
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Ejecuta el test y obtiene el reporte
    outcome = yield
    report = outcome.get_result()
    
    # Si el test falla en la fase de "call" (ejecución)
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            # Crear directorio si no existe
            if not os.path.exists("screenshots"):
                os.makedirs("screenshots")
                
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            file_name = f"screenshots/{item.name}_{timestamp}.png"
            driver.save_screenshot(file_name)
            logger.error(f"Test fallido: {item.name}. Captura guardada en: {file_name}")
    
    # Log de estado de cada test
    if report.when == "call":
        if report.passed:
            logger.info(f"Test pasado: {item.name}")
        elif report.failed:
            logger.error(f"Test fallido: {item.name}")
            
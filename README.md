# Proyecto Final de QA Automation

## Descripción
Este proyecto es una suite de automatización de pruebas diseñada para validar el sitio web de práctica [Sauce Demo](https://www.saucedemo.com/) y la API pública [ReqRes](https://reqres.in/). El framework implementa buenas prácticas de desarrollo, incluyendo el patrón **Page Object Model (POM)** y parametrización de datos.

## Tecnologías Utilizadas
* **Lenguaje:** Python
* **Framework de Testing:** Pytest
* **Automatización UI:** Selenium WebDriver
* **Automatización API:** Requests
* **Reportes:** pytest-html
* **Gestión de Dependencias:** pip / requirements.txt

## Estructura del Proyecto
```text
proyecto-final-automation-testing-julian-salazar/
├── data/               # Archivos JSON con datos de prueba
├── pages/              # Clases Page Object Model (POM)
├── tests/              # Suites de pruebas (ui/ y api/)
├── utils/              # Funciones auxiliares
├── screenshots/        # Capturas de pantalla automáticas en caso de error
├── reports/            # Reportes HTML generados
├── conftest.py         # Configuración central (fixtures, hooks, logging)
├── pytest.ini          # Configuración de ejecución
├── requirements.txt    # Dependencias del proyecto
└── README.md           # Documentación
git clone <URL_DE_TU_REPOSITORIO>
   cd proyecto-final-automation-testing-julian-salazar

Crear y activar entorno virtual (Windows):

Bash
   python -m venv venv
   .\venv\Scripts\activate
Instalar dependencias:

Bash
   pip install -r requirements.txt
Ejecución de Pruebas
Ejecuta el siguiente comando en la raíz del proyecto para realizar todas las pruebas:

Bash
pytest
Reportes y Logs
Reporte HTML: Tras la ejecución, abre el archivo reports/report.html en tu navegador. Incluye los resultados, duración y capturas de pantalla de los fallos.

Logging: Revisa el archivo execution.log generado en la raíz para ver el seguimiento detallado de la ejecución de cada paso.

Autor
Julian Jose Salazar Lopez
Software Quality Assurance y Automation.
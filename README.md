# Framework Modular de Machine Learning para Análisis Predictivo Empresarial

Prototipo funcional en Python desarrollado para atender la problemática operativa de **Red Comercial Boreal** mediante los estándares de ingeniería de software de **Lúmina Datos Operativos**. 

El sistema implementa un flujo desacoplado de extremo a extremo (*end-to-end*) bajo el paradigma de **Programación Orientada a Objetos (POO)** y los principios de diseño **SOLID**, permitiendo ingerir datos transaccionales, sanear anomalías, transformar variables sin fuga de datos (*data leakage*), entrenar y comparar modelos de regresión supervisada y generar reportes ejecutivos automatizados.

---

## Tabla de Contenidos
1. [Estructura del Proyecto](#estructura-del-proyecto)
2. [Descripción de los Módulos](#descripción-de-los-módulos)
3. [Requisitos del Sistema](#requisitos-del-sistema)
4. [Instalación](#instalación)
5. [Ejecución](#ejecución)
6. [Artefactos Generados](#artefactos-generados)
7. [Solución de Problemas Frecuentes](#solución-de-problemas-frecuentes)

---

## Estructura del Proyecto

```text
proyecto-boreal-ml/
├── src/
│   ├── __init__.py          # Inicialización del paquete fuente
│   ├── loader.py            # Ingestión segura de CSV y recuperación de codificación
│   ├── cleaner.py           # Limpieza estadística (duplicados, nulos y acotamiento IQR)
│   ├── preprocessor.py      # Escalado y codificación One-Hot aislados en Pipeline
│   ├── visualizer.py        # Generación automatizada de gráficos exploratorios (.png)
│   ├── trainer.py           # Entrenamiento comparativo (Random Forest y Ridge) y CV
│   ├── evaluator.py         # Cálculo de métricas MAE, RMSE y R² en conjunto de prueba
│   └── reporter.py          # Compilación de reporte ejecutivo (.md) y métricas (.json)
├── outputs/                 # Carpeta generada automáticamente con gráficos y reportes
├── main.py                  # Script orquestador principal del pipeline
├── ventas_boreal_15k.csv    # Conjunto de datos transaccionales de prueba (15,045 filas)
├── requirements.txt         # Dependencias del proyecto con versiones mínimas
└── README.md                # Documentación técnica y guía de ejecución
```

---

## Descripción de los Módulos

| Módulo | Clase Principal | Responsabilidad |
| :--- | :--- | :--- |
| `src/loader.py` | `BorealDataLoader` | Lee archivos CSV con parseo de fechas (`timestamp`) y respaldo automático de codificación (`utf-8` a `latin-1`). |
| `src/cleaner.py` | `BorealDataCleaner` | Elimina duplicados exactos aplicando `.copy()`, imputa valores nulos (mediana en precios, cero en inventario) y acota *outliers* con Rango Intercuartílico (IQR). |
| `src/preprocessor.py` | `BorealDataPreprocessor` | Separa variables predictoras, estandariza numéricas (`StandardScaler`) y codifica categóricas (`OneHotEncoder`) mediante `ColumnTransformer`. |
| `src/visualizer.py` | `BorealExploratoryVisualizer` | Exporta en alta resolución (300 dpi) la matriz de correlación y el gráfico de dispersión entre inventario y unidades vendidas. |
| `src/trainer.py` | `BorealModelTrainer` | Ejecuta validación cruzada (*k-fold*) y entrena comparativamente **Random Forest Regressor** y **Ridge Regression**. |
| `src/evaluator.py` | `BorealModelEvaluator` | Evalúa ambos estimadores sobre el conjunto de prueba independiente (20%) calculando `MAE`, `RMSE` y $R^2$. |
| `src/reporter.py` | `BorealReportGenerator` | Genera automáticamente el reporte ejecutivo en Markdown y el resumen estructurado de métricas en JSON. |

---

## Requisitos del Sistema

* **Sistema Operativo:** Windows 10/11, Linux o macOS.
* **Lenguaje:** Python **3.10.11** o superior.
* **Gestor de paquetes:** `pip` actualizado.
* **Librerías requeridas** (definidas en `requirements.txt`):
  * `pandas>=2.0.0`
  * `numpy>=1.24.0`
  * `scikit-learn>=1.2.0`
  * `matplotlib>=3.7.0`
  * `seaborn>=0.12.0`

---

## Instalación

1. **Ubicar la carpeta del proyecto:**
   Descomprime el archivo entregado o clona el repositorio y abre una terminal en el directorio raíz donde se encuentra `main.py`:
   ```bash
   cd ruta/del/proyecto-boreal-ml
   ```

2. **Crear un entorno virtual (recomendado):**
   ```bash
   python -m venv venv
   ```

3. **Activar el entorno virtual:**
   * En **Windows (PowerShell o CMD)**:
     ```bash
     venv\Scripts\activate
     ```
   * En **Linux / macOS**:
     ```bash
     source venv/bin/activate
     ```

4. **Instalar las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

---

## Ejecución

1. Asegúrate de que el archivo de datos `ventas_boreal_15k.csv` esté ubicado en el directorio raíz del proyecto junto a `main.py`.
2. Ejecuta el script orquestador principal desde la terminal:
   ```bash
   python main.py
   ```

### Flujo de Ejecución en Consola
Al correr `python main.py`, el sistema ejecutará de manera secuencial las 7 etapas del pipeline mostrando los registros (`INFO`) de progreso y finalizará imprimiendo en terminal la **tabla comparativa de modelos** (`CV R2 Promedio`, `MAE`, `RMSE` y `R2 Test`) sin advertencias de memoria (`SettingWithCopyWarning`).

---

## Artefactos Generados

Al finalizar la ejecución, el framework creará automáticamente el directorio `outputs/` con los siguientes archivos:

* `outputs/correlation_heatmap.png`: Mapa de calor de correlaciones lineales entre variables numéricas (`300 dpi`).
* `outputs/stock_vs_sales.png`: Diagrama de dispersión de `stock_level` frente a `units_sold` segmentado por `is_promo` (`300 dpi`).
* `outputs/reporte_ejecutivo_boreal.md`: Documento ejecutivo en formato Markdown con la tabla comparativa de modelos y hallazgos estratégicos.
* `outputs/metrics_summary.json`: Archivo estructurado en formato JSON con los indicadores cuantitativos de validación cruzada y prueba para cada algoritmo.

---

## Solución de Problemas Frecuentes

* **`ModuleNotFoundError: No module named 'src'`**: Asegúrate de ejecutar `python main.py` directamente desde la carpeta raíz del proyecto y no desde el interior de `src/`.
* **`FileNotFoundError` al cargar el CSV**: Verifica que `ventas_boreal_15k.csv` esté en la misma carpeta que `main.py` y conserve exactamente ese nombre.
* **Error de instalación de paquetes**: Actualiza `pip` antes de instalar dependencias mediante `python -m pip install --upgrade pip` y vuelve a correr `pip install -r requirements.txt`.
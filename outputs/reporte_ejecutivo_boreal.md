# Reporte Ejecutivo de Análisis Predictivo - Red Comercial Boreal
**Consultora:** Lúmina Datos Operativos  
**Fecha de Emisión:** Diciembre de 2026  

## 1. Resumen Comparativo de Desempeño de Modelos
Los modelos supervisados evaluados sobre los flujos de inventario y transacciones comerciales de Red Comercial Boreal han arrojado los siguientes indicadores clave de rendimiento:

| Modelo Evaluado | Validación Cruzada ($R^2$ Promedio) | MAE (Unidades) | RMSE (Unidades) | $R^2$ (Prueba) |
| :--- | :--- | :--- | :--- | :--- |
| Random Forest Regressor | `0.2485 (+/- 0.0079)` | `2.2323` | `2.9076` | `0.2544` |
| Ridge Regression | `0.3534 (+/- 0.0125)` | `2.0779` | `2.7029` | `0.3557` |

## 2. Hallazgos Estratégicos
1. **Control de Abastecimiento:** El Error Absoluto Medio (MAE) establece una referencia directa para definir el margen de inventario de seguridad (*safety stock*) en sucursales de alta rotación.
2. **Diagnóstico de Señal Predictiva:** La comparativa entre un modelo de ensamble no lineal (*Random Forest Regressor*) y un modelo lineal regularizado (*Ridge Regression*) permite auditar el equilibrio entre complejidad algorítmica y capacidad de generalización antes de integrar históricos reales.

---
*Reporte generado automáticamente por el Framework Modular de Lúmina.*

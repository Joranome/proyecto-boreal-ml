import json
import logging
import os
from typing import Dict


class BorealReportGenerator:
    def __init__(
        self,
        metrics: Dict[str, Dict[str, float]],
        output_dir: str = "outputs",
    ):
        self.metrics = metrics
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def generate_markdown_report(self) -> str:
        report_path = os.path.join(
            self.output_dir, "reporte_ejecutivo_boreal.md"
        )

        table_rows = ""
        for model_name, vals in self.metrics.items():
            cv_mean = vals.get("CV_R2_Mean", 0.0)
            cv_std = vals.get("CV_R2_Std", 0.0)
            mae = vals.get("MAE", 0.0)
            rmse = vals.get("RMSE", 0.0)
            r2 = vals.get("R2_Score", 0.0)
            table_rows += (
                f"| {model_name} | `{cv_mean:.4f} (+/- {cv_std:.4f})` "
                f"| `{mae:.4f}` | `{rmse:.4f}` | `{r2:.4f}` |\n"
            )

        content = f"""# Reporte Ejecutivo de Análisis Predictivo - Red Comercial Boreal
**Consultora:** Lúmina Datos Operativos  
**Fecha de Emisión:** Diciembre de 2026  

## 1. Resumen Comparativo de Desempeño de Modelos
Los modelos supervisados evaluados sobre los flujos de inventario y transacciones comerciales de Red Comercial Boreal han arrojado los siguientes indicadores clave de rendimiento:

| Modelo Evaluado | Validación Cruzada ($R^2$ Promedio) | MAE (Unidades) | RMSE (Unidades) | $R^2$ (Prueba) |
| :--- | :--- | :--- | :--- | :--- |
{table_rows}
## 2. Hallazgos Estratégicos
1. **Control de Abastecimiento:** El Error Absoluto Medio (MAE) establece una referencia directa para definir el margen de inventario de seguridad (*safety stock*) en sucursales de alta rotación.
2. **Diagnóstico de Señal Predictiva:** La comparativa entre un modelo de ensamble no lineal (*Random Forest Regressor*) y un modelo lineal regularizado (*Ridge Regression*) permite auditar el equilibrio entre complejidad algorítmica y capacidad de generalización antes de integrar históricos reales.

---
*Reporte generado automáticamente por el Framework Modular de Lúmina.*
"""
        with open(report_path, "w", encoding="utf-8") as file_md:
            file_md.write(content)

        json_path = os.path.join(self.output_dir, "metrics_summary.json")
        with open(json_path, "w", encoding="utf-8") as file_json:
            json.dump(self.metrics, file_json, indent=4)

        logging.info(f"Reporte ejecutivo generado en: {report_path}")
        logging.info(f"Resumen de métricas exportado en: {json_path}")
        return report_path
import logging
import os
from sklearn.model_selection import train_test_split

from src.cleaner import BorealDataCleaner
from src.evaluator import BorealModelEvaluator
from src.loader import BorealDataLoader
from src.preprocessor import BorealDataPreprocessor
from src.reporter import BorealReportGenerator
from src.trainer import BorealModelTrainer
from src.visualizer import BorealExploratoryVisualizer


def main() -> None:
        print("=== INICIANDO PIPELINE ANALÍTICO LUMINA BOREAL ===")

        # 1. Ingestión de datos
        data_path = os.path.join("ventas_boreal_prueba_2.csv")
        loader = BorealDataLoader(data_path)
        df_raw = loader.load_data()

        if df_raw is None:
                print("Error crítico: No se pudo cargar el conjunto de datos. Verifique la ruta.")
                return

        # 2. Limpieza y sanitización
        cleaner = BorealDataCleaner(df_raw)
        df_clean = cleaner.clean()

        # 3. Visualización exploratoria
        visualizer = BorealExploratoryVisualizer(df_clean)
        visualizer.plot_correlation_heatmap()
        visualizer.plot_stock_vs_sales()

        # 4. Preprocesamiento y partición sin fuga de datos
        preprocessor = BorealDataPreprocessor()
        numeric_cols = ["unit_price", "stock_level", "is_promo"]
        categorical_cols = ["store_id", "product_id"]

        pipeline = preprocessor.build_pipeline(numeric_cols, categorical_cols)
        X, y = preprocessor.transform_features(df_clean, target_col="units_sold")

        X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.2, random_state=42
        )

        X_train_processed = pipeline.fit_transform(X_train)
        X_test_processed = pipeline.transform(X_test)

        # 5. Entrenamiento comparativo y validación cruzada
        trainer = BorealModelTrainer(n_estimators=50, alpha=1.0, random_state=42)
        cv_results = trainer.evaluate_cross_validation(
                X_train_processed, y_train, cv=5
        )
        trained_models = trainer.train_all(X_train_processed, y_train)

        # 6. Evaluación sobre conjunto de prueba
        evaluator = BorealModelEvaluator(
                trained_models, X_test_processed, y_test
        )
        metrics = evaluator.evaluate_all(cv_results=cv_results)

        # 7. Generación de reportes ejecutivos y estructurados
        reporter = BorealReportGenerator(metrics)
        report_file = reporter.generate_markdown_report()

        # Resumen comparativo en terminal
        print("\n" + "=" * 82)
        print("RESUMEN COMPARATIVO DE MODELOS - RED COMERCIAL BOREAL")
        print("=" * 82)
        print(
                f"{'Modelo Evaluado':<26} | {'CV R2 Promedio':<20} | {'MAE':<8} | {'RMSE':<8} | {'R2 Test':<8}"
        )
        print("-" * 82)
        for model_name, vals in metrics.items():
                cv_str = f"{vals['CV_R2_Mean']:.4f} (+/- {vals['CV_R2_Std']:.4f})"
                print(
                        f"{model_name:<26} | {cv_str:<20} | {vals['MAE']:<8.4f} | "
                        f"{vals['RMSE']:<8.4f} | {vals['R2_Score']:<8.4f}"
                )
        print("=" * 82 + "\n")

        print("=== PIPELINE FINALIZADO EXITOSAMENTE ===")
        print(f"Reporte ejecutivo disponible en: {report_file}")
        logging.info("Ejecución completada sin advertencias.")


if __name__ == "__main__":
        main()
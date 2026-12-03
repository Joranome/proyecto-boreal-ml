from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np
import logging

class BorealModelEvaluator:
    def __init__(self, trained_models: dict, x_test, y_test):
        self.trained_models = trained_models
        self.x_test = x_test
        self.y_test = y_test

    def evaluate_all(self, cv_results: dict = None) -> dict:
        comparison_metrics = {}
        for name, model in self.trained_models.items():
            predictions = model.predict(self.x_test)
            mae = float(mean_absolute_error(self.y_test, predictions))
            rmse = float(np.sqrt(mean_squared_error(self.y_test, predictions)))
            r2 = float(r2_score(self.y_test, predictions))

            entry = {"MAE": mae, "RMSE": rmse, "R2_Score": r2}
            if cv_results and name in cv_results:
                entry["CV_R2_Mean"] = cv_results[name]["cv_r2_mean"]
                entry["CV_R2_Std"] = cv_results[name]["cv_r2_std"]
            comparison_metrics[name] = entry
        return comparison_metrics

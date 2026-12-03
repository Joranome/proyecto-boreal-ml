from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.model_selection import cross_val_score
import logging

class BorealModelTrainer:
    def __init__(self, n_estimators: int = 50, alpha: float = 1.0, random_state: int = 42):
        self.models = {
            "Random Forest Regressor": RandomForestRegressor(
                n_estimators=n_estimators, random_state=random_state
            ),
            "Ridge Regression": Ridge(alpha=alpha),
        }
        self.trained_models = {}

    def train_all(self, x_train, y_train):
        for name, model in self.models.items():
            model.fit(x_train, y_train)
            self.trained_models[name] = model
        return self.trained_models

    def evaluate_cross_validation(self, x_train, y_train, cv: int = 5):
        cv_results = {}
        for name, model in self.models.items():
            scores = cross_val_score(model, x_train, y_train, cv=cv, scoring='r2')
            cv_results[name] = {
                "cv_r2_mean": float(scores.mean()),
                "cv_r2_std": float(scores.std()),
            }
        return cv_results

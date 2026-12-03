import pandas as pd
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from typing import Tuple

class BorealDataPreprocessor:
    def __init__(self):
        self.preprocessor = None

    def build_pipeline(self, numeric_features: list, categorical_features: list) -> Pipeline:
        numeric_transformer = StandardScaler()
        categorical_transformer = OneHotEncoder(handle_unknown='ignore', sparse_output=False)

        self.preprocessor = ColumnTransformer(
            transformers=[
                ('num', numeric_transformer, numeric_features),
                ('cat', categorical_transformer, categorical_features)
            ]
        )
        return Pipeline(steps=[('preprocessor', self.preprocessor)])

    def transform_features(self, df: pd.DataFrame, target_col: str) -> Tuple[pd.DataFrame, pd.Series]:
        X = df.drop(columns=[target_col, 'timestamp'], errors='ignore')
        y = df[target_col]
        return X, y

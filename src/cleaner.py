import pandas as pd
import numpy as np
import logging

class BorealDataCleaner:
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()

    def clean(self) -> pd.DataFrame:
        initial_rows = len(self.df)
        
        self.df = self.df.drop_duplicates().copy()
        
        if 'unit_price' in self.df.columns:
            median_price = self.df['unit_price'].median()
            self.df['unit_price'] = self.df['unit_price'].fillna(median_price)
            
        if 'stock_level' in self.df.columns:
            self.df['stock_level'] = self.df['stock_level'].fillna(0)

        if 'units_sold' in self.df.columns:
            Q1 = self.df['units_sold'].quantile(0.25)
            Q3 = self.df['units_sold'].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR

            self.df['units_sold'] = np.clip(self.df['units_sold'], lower_bound, upper_bound)
        
        final_rows = len(self.df)
        logging.info(f"Limpieza finalizada. Filas eliminadas (duplicados): {initial_rows - final_rows}")
        return self.df

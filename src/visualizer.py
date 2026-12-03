import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import logging
import os

class BorealExploratoryVisualizer:
    def __init__(self, df: pd.DataFrame, output_dir: str = "outputs"):
        self.df = df
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)
        sns.set_theme(style="whitegrid")

    def plot_correlation_heatmap(self) -> str:
        plt.figure(figsize=(8, 6))
        numeric_df = self.df.select_dtypes(include=['float64', 'int64'])
        corr = numeric_df.corr()
        
        sns.heatmap(corr, annot=True, cmap="Blues", fmt=".2f", linewidths=0.5)
        plt.title("Matriz de Correlación - Variables de Telemetría e Inventario", fontsize=12, weight='bold')
        
        output_path = os.path.join(self.output_dir, "correlation_heatmap.png")
        plt.savefig(output_path, bbox_inches='tight', dpi=300)
        plt.close()
        logging.info(f"Visualización exportada: {output_path}")
        return output_path

    def plot_stock_vs_sales(self) -> str:
        plt.figure(figsize=(9, 5))
        sns.scatterplot(data=self.df, x='stock_level', y='units_sold', hue='is_promo', palette='viridis', alpha=0.7)
        plt.title("Relación entre Stock Disponible y Unidades Vendidas", fontsize=12, weight='bold')
        plt.xlabel("Nivel de Stock (Stock Level)")
        plt.ylabel("Unidades Vendidas (Units Sold)")
        
        output_path = os.path.join(self.output_dir, "stock_vs_sales.png")
        plt.savefig(output_path, bbox_inches='tight', dpi=300)
        plt.close()
        logging.info(f"Visualización exportada: {output_path}")
        return output_path

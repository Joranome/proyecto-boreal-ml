import pandas as pd
import logging
from typing import Optional

logging.basicConfig(level=logging.INFO, format='%(asctime)s - [%(levelname)s] - %(message)s')

class BorealDataLoader:
    def __init__(self, file_path: str):
        self.file_path = file_path

    def load_data(self) -> Optional[pd.DataFrame]:
        try:
            logging.info(f"Iniciando carga de datos desde: {self.file_path}")
            df = pd.read_csv(self.file_path, parse_dates=['timestamp'], encoding='utf-8')
            logging.info(f"Datos cargados exitosamente. Dimensiones iniciales: {df.shape}")
            return df
        except FileNotFoundError:
            logging.error(f"El archivo especificado no fue encontrado: {self.file_path}")
            return None
        except UnicodeDecodeError:
            logging.error(f"Error de codificación (encoding) al leer el archivo. Intentando con latin-1...")
            try:
                df = pd.read_csv(self.file_path, parse_dates=['timestamp'], encoding='latin-1')
                return df
            except Exception as e:
                logging.error(f"Falló la recuperación secundaria de codificación: {e}")
                return None
        except Exception as e:
            logging.error(f"Error inesperado al cargar los datos: {e}")
            return None

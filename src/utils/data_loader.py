import pandas as pd
import os
from typing import Dict, List

class DataLoader:
    """Chargeur de données centralisé"""
    
    @staticmethod
    def load_all_data(data_path: str) -> Dict[str, pd.DataFrame]:
        """Charge toutes les données disponibles"""
        data_files = {}
        
        try:
            for file in os.listdir(data_path):
                if file.endswith('.csv'):
                    file_path = os.path.join(data_path, file)
                    df_name = file.replace('.csv', '').replace('-', '_').lower()
                    data_files[df_name] = pd.read_csv(file_path)
                    print(f"✅ Chargé: {file}")
            
            return data_files
        except Exception as e:
            print(f"❌ Erreur chargement données: {e}")
            return {}
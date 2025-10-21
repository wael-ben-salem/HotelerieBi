import pandas as pd
from typing import Dict, Any

class KPICalculator:
    """Calculateur de KPIs génériques"""
    
    @staticmethod
    def calculate_financial_kpis(data: pd.DataFrame) -> Dict[str, Any]:
        """Calcule les KPIs financiers de base"""
        if data.empty:
            return {}
        
        kpis = {}
        
        if 'TotalAmount' in data.columns:
            kpis['total_revenue'] = data['TotalAmount'].sum()
        
        if 'RoomRevenue' in data.columns:
            kpis['room_revenue'] = data['RoomRevenue'].sum()
        
        if 'OperatingCosts' in data.columns:
            kpis['total_costs'] = data['OperatingCosts'].sum()
        
        return kpis
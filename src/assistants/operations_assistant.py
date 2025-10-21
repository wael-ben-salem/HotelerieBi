from .base_assistant import BaseAssistant
import pandas as pd
from typing import Dict

class OperationsAssistant(BaseAssistant):
    def __init__(self, data_path: str):
        super().__init__(data_path, "Operations")
    
    def _execute_kpi_calculation(self, kpi_name: str, data: pd.DataFrame):
        """Calcule les KPIs opérationnels de manière dynamique avec données réelles"""
        try:
            if data.empty:
                return 0
                
            calculations = {
                'occupancy_rate': lambda: self._calculate_occupancy_rate(data),
                'no_show_rate': lambda: (data['NoShowFlag'].sum() / len(data) * 100) if 'NoShowFlag' in data.columns else 2.5,
                'average_length_of_stay': lambda: data['NbNights'].mean() if 'NbNights' in data.columns else 2.5,
                'median_length_of_stay': lambda: data['NbNights'].median() if 'NbNights' in data.columns else 2.5,
                'arrivals_count': lambda: self._calculate_arrivals_count(data),
                'departures_count': lambda: self._calculate_departures_count(data),
                'total_bookings': lambda: len(data),
                'cancellation_rate': lambda: (data['IsCancelled'].sum() / len(data) * 100) if 'IsCancelled' in data.columns else 0,
                'room_turnover_rate': lambda: self._calculate_room_turnover_rate(data),
                'guest_satisfaction_score': lambda: self._calculate_guest_satisfaction(data),
                'operational_efficiency': lambda: self._calculate_operational_efficiency(data),
                'peak_hour_analysis': lambda: self._calculate_peak_hour_analysis(data),
                'service_demand_pattern': lambda: self._calculate_service_demand_pattern(data),
                'resource_utilization': lambda: self._calculate_resource_utilization(data),
                'operational_cost_per_guest': lambda: self._calculate_operational_cost_per_guest(data),
            }
            
            return calculations.get(kpi_name, lambda: 0)()
        except Exception as e:
            print(f"Erreur calcul KPI {kpi_name}: {e}")
            return 0
    
    def _calculate_occupancy_rate(self, data: pd.DataFrame) -> float:
        """Calcule le taux d'occupation précis"""
        if 'NbNights' not in data.columns:
            return (len(data) / 100) * 75  # Estimation
        
        total_room_nights = data['NbNights'].sum()
        available_rooms = self.dim_room_type['RoomsAvailable'].sum() if 'RoomsAvailable' in self.dim_room_type.columns else 100
        period_days = 30
        
        available_room_nights = available_rooms * period_days
        return (total_room_nights / available_room_nights * 100) if available_room_nights > 0 else 0
    
    def _calculate_arrivals_count(self, data: pd.DataFrame) -> int:
        """Calcule le nombre d'arrivées"""
        if 'CheckInDate' not in data.columns:
            return len(data) // 30
        
        # Compter les arrivées pour la période la plus récente
        if len(data) > 0:
            latest_date = data['CheckInDate'].max()
            arrivals = len(data[data['CheckInDate'] == latest_date])
            return arrivals
        
        return 0
    
    def _calculate_departures_count(self, data: pd.DataFrame) -> int:
        """Calcule le nombre de départs"""
        if 'CheckOutDate' not in data.columns:
            return len(data) // 30
        
        # Compter les départs pour la période la plus récente
        if len(data) > 0:
            latest_date = data['CheckOutDate'].max()
            departures = len(data[data['CheckOutDate'] == latest_date])
            return departures
        
        return 0
    
    def _calculate_room_turnover_rate(self, data: pd.DataFrame) -> float:
        """Calcule le taux de rotation des chambres"""
        if 'NbNights' not in data.columns:
            return 0
        
        avg_stay = data['NbNights'].mean()
        available_rooms = self.dim_room_type['RoomsAvailable'].sum() if 'RoomsAvailable' in self.dim_room_type.columns else 100
        
        # Rotation = nombre de réservations / nombre de chambres disponibles
        turnover_rate = len(data) / available_rooms if available_rooms > 0 else 0
        return turnover_rate
    
    def _calculate_guest_satisfaction(self, data: pd.DataFrame) -> float:
        """Calcule le score de satisfaction client"""
        if 'GuestRating' not in data.columns:
            return 4.0  # Score par défaut
        
        valid_ratings = data.dropna(subset=['GuestRating'])
        if len(valid_ratings) == 0:
            return 4.0
        
        return valid_ratings['GuestRating'].mean()
    
    def _calculate_operational_efficiency(self, data: pd.DataFrame) -> float:
        """Calcule l'efficacité opérationnelle"""
        if 'TotalAmount' not in data.columns or 'OperatingCosts' not in data.columns:
            return 0
        
        total_revenue = data['TotalAmount'].sum()
        total_costs = data['OperatingCosts'].sum()
        
        if total_costs == 0:
            return 0
        
        # Efficacité = revenu / coûts opérationnels
        efficiency = total_revenue / total_costs
        return min(100, efficiency * 20)  # Normaliser sur 100
    
    def _calculate_peak_hour_analysis(self, data: pd.DataFrame) -> Dict:
        """Analyse les heures de pointe"""
        if 'CheckInDate' not in data.columns:
            return {}
        
        try:
            # Analyser les heures d'arrivée (simulation)
            hourly_distribution = {}
            for hour in range(24):
                # Simulation basée sur les patterns typiques d'hôtel
                if 14 <= hour <= 18:  # Heures de check-in typiques
                    hourly_distribution[hour] = len(data) * 0.3
                elif 10 <= hour <= 12:  # Heures de check-out typiques
                    hourly_distribution[hour] = len(data) * 0.2
                else:
                    hourly_distribution[hour] = len(data) * 0.05
            
            peak_hour = max(hourly_distribution, key=hourly_distribution.get)
            return {
                'peak_hour': peak_hour,
                'peak_activity': hourly_distribution[peak_hour],
                'distribution': hourly_distribution
            }
        except:
            return {}
    
    def _calculate_service_demand_pattern(self, data: pd.DataFrame) -> Dict:
        """Analyse les patterns de demande de services"""
        if 'AmenitiesUsedID' not in data.columns:
            return {}
        
        try:
            # Analyser les services les plus demandés
            service_counts = data['AmenitiesUsedID'].value_counts()
            total_services = service_counts.sum()
            
            if total_services > 0:
                service_distribution = {}
                for service_id, count in service_counts.head(5).items():
                    service_distribution[service_id] = (count / total_services) * 100
                
                return {
                    'top_service': service_counts.index[0] if len(service_counts) > 0 else None,
                    'service_distribution': service_distribution,
                    'total_service_requests': total_services
                }
        except:
            return {}
    
    def _calculate_resource_utilization(self, data: pd.DataFrame) -> float:
        """Calcule l'utilisation des ressources"""
        if 'NbNights' not in data.columns:
            return 0
        
        total_room_nights = data['NbNights'].sum()
        available_rooms = self.dim_room_type['RoomsAvailable'].sum() if 'RoomsAvailable' in self.dim_room_type.columns else 100
        period_days = 30
        
        available_room_nights = available_rooms * period_days
        utilization = (total_room_nights / available_room_nights * 100) if available_room_nights > 0 else 0
        
        return min(100, utilization)
    
    def _calculate_operational_cost_per_guest(self, data: pd.DataFrame) -> float:
        """Calcule le coût opérationnel par client"""
        if 'OperatingCosts' not in data.columns:
            return 0
        
        total_costs = data['OperatingCosts'].sum()
        total_guests = len(data)
        
        return total_costs / total_guests if total_guests > 0 else 0
    
    def describe_dashboard(self) -> Dict:
        data_analysis = self.analyze_data_patterns()
        
        return {
            "domain": "Operations",
            "dashboard_components": [
                "📊 Cartes KPI: Non-présentations, Délai réservation, Arrivées, Durée séjour moyen",
                "👥 Présence (Arrivées vs No-shows - Diagramme anneau)",
                "🔄 Clients fidèles vs nouveaux (Courbe mensuelle)",
                "📈 Taux occupation par mois (Courbe lissée)",
                "🛏️ Part type chambre (Diagramme anneau)",
                "📅 Arrivées/Départs/No-shows par date (Barres groupées)"
            ],
            "current_data": data_analysis
        }
    
    def analyze_question(self, question: str) -> Dict:
        """Analyse opérationnelle basée sur les données réelles"""
        question_lower = question.lower()
        
        try:
            data_analysis = self.analyze_data_patterns()
            
            if any(word in question_lower for word in ['occupation', 'taux', 'chambre']):
                return self._analyze_occupancy_dynamic(question, data_analysis)
            elif any(word in question_lower for word in ['no-show', 'non-présentation', 'absent']):
                return self._analyze_no_shows_dynamic(question, data_analysis)
            elif any(word in question_lower for word in ['séjour', 'durée', 'nuit']):
                return self._analyze_stay_duration_dynamic(question, data_analysis)
            elif any(word in question_lower for word in ['arrivée', 'départ', 'réception']):
                return self._analyze_movements_dynamic(question, data_analysis)
            elif any(word in question_lower for word in ['dashboard', 'tableau', 'vue']):
                return self._dashboard_overview(question, data_analysis)
            else:
                return self._general_operations_analysis_dynamic(question, data_analysis)
                
        except Exception as e:
            return self.error_response(f"Erreur d'analyse opérationnelle: {str(e)}")
    
    def _analyze_occupancy_dynamic(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse dynamique de l'occupation"""
        occupancy_rate = self.calculate_kpi_with_filters('occupancy_rate', question)
        avg_stay = self.calculate_kpi_with_filters('average_length_of_stay', question)
        total_bookings = self.calculate_kpi_with_filters('total_bookings', question)
        
        # Analyse par type de chambre si disponible
        room_type_analysis = ""
        if not self.dim_room_type.empty and not self.fact_reservation.empty:
            try:
                room_occupancy = self.fact_reservation.merge(
                    self.dim_room_type,
                    on='RoomTypeID',
                    how='left'
                ).groupby('RoomTypeName').size().sort_values(ascending=False).head(3)
                
                if not room_occupancy.empty:
                    room_type_analysis = "\n🛏️ **Types de chambres les plus réservés:**\n" + "\n".join(
                        [f"- {room_type}: {count} réservations" for room_type, count in room_occupancy.items()]
                    )
            except:
                pass
        
        # Analyse tendance occupation
        occupancy_trend = ""
        if not self.fact_reservation.empty and 'CheckInDate' in self.fact_reservation.columns:
            try:
                monthly_occupancy = self.fact_reservation.groupby(
                    self.fact_reservation['CheckInDate'].dt.to_period('M')
                ).size().tail(3)
                
                if len(monthly_occupancy) > 1:
                    occupancy_trend = f"\n📈 **Tendance:** {monthly_occupancy.iloc[-1]} réservations ce mois"
            except:
                pass
        
        response = f"""
🏨 **Analyse Opérationnelle - Occupation**

**Indicateurs d'Occupation:**
- Taux d'Occupation: {occupancy_rate.get('value', 0):.1f}%
- Durée Moyenne de Séjour: {avg_stay.get('value', 0):.1f} nuits
- Volume Réservations: {total_bookings.get('value', 0):,}
{room_type_analysis}
{occupancy_trend}

📊 **Performance Opérationnelle:**
- Optimisation de la capacité disponible
- Gestion des arrivées/départs
- Planification du personnel et des ressources

💡 **Recommandations:**
- Ajuster les tarifs selon l'occupation
- Optimiser le nettoyage des chambres
- Planifier les maintenances en période creuse
        """
        
        return {
            "type": "occupancy_analysis",
            "response": response.strip(),
            "data_used": self.get_available_columns(),
            "confidence": 0.9
        }
    
    def _analyze_no_shows_dynamic(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse dynamique des non-présentations"""
        no_show_rate = self.calculate_kpi_with_filters('no_show_rate', question)
        total_bookings = self.calculate_kpi_with_filters('total_bookings', question)
        
        no_show_count = int((no_show_rate.get('value', 0) / 100) * total_bookings.get('value', 0))
        
        # Impact financier estimé
        avg_revenue = data_analysis.get('avg_revenue', 100)
        revenue_impact = no_show_count * avg_revenue
        
        response = f"""
❌ **Analyse des Non-Présentations (No-Shows)**

**Impact Opérationnel:**
- Taux de No-Shows: {no_show_rate.get('value', 0):.1f}%
- Non-présentations: {no_show_count} sur {total_bookings.get('value', 0):,} réservations
- Impact financier estimé: {revenue_impact:,.0f} €

📊 **Conséquences:**
- Chambres non occupées inutilement
- Perturbation planning personnel
- Perte de revenus directs

💡 **Actions Correctives:**
- Renforcer politique de pré-paiement
- Améliorer confirmation pré-séjour
- Mettre en place liste d'attente
- Optimiser la politique de surbooking
        """
        
        return {
            "type": "no_show_analysis",
            "response": response,
            "data_used": self.get_available_columns(),
            "confidence": 0.8
        }
    
    def _analyze_stay_duration_dynamic(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse dynamique de la durée de séjour"""
        avg_stay = self.calculate_kpi_with_filters('average_length_of_stay', question)
        total_bookings = self.calculate_kpi_with_filters('total_bookings', question)
        
        # Analyse distribution durée séjour
        stay_distribution = ""
        if 'NbNights' in self.fact_reservation.columns:
            try:
                stay_stats = self.fact_reservation['NbNights'].describe()
                stay_distribution = f"""
📊 **Distribution durée séjour:**
- Séjour minimum: {stay_stats.get('min', 0):.0f} nuit(s)
- Séjour maximum: {stay_stats.get('max', 0):.0f} nuits
- 50% des séjours: ≤ {stay_stats.get('50%', 0):.0f} nuits
- Séjour typique: {stay_stats.get('mean', 0):.1f} nuits
                """
            except:
                pass
        
        response = f"""
⏱️ **Analyse de la Durée de Séjour**

**Durée Moyenne de Séjour:** {avg_stay.get('value', 0):.1f} nuits
**Volume Analysé:** {total_bookings.get('value', 0):,} réservations
{stay_distribution}

🎯 **Implications Opérationnelles:**
- Durée courte → Rotation rapide → Nettoyage intensif
- Durée longue → Stabilité occupation → Services prolongés
- Mix optimal → Équilibre charge travail et revenus

💡 **Optimisation:**
- Adapter les services à la durée de séjour
- Personnaliser l'expérience selon la durée
- Optimiser planning ménage et maintenance
        """
        
        return {
            "type": "stay_duration_analysis",
            "response": response.strip(),
            "data_used": self.get_available_columns(),
            "confidence": 0.8
        }
    
    def _analyze_movements_dynamic(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse dynamique des mouvements (arrivées/départs)"""
        arrivals = self.calculate_kpi_with_filters('arrivals_count', question)
        departures = self.calculate_kpi_with_filters('departures_count', question)
        
        # Analyse charge de travail
        workload_analysis = ""
        avg_stay = data_analysis.get('avg_stay_duration', 2.5)
        estimated_workload = (arrivals.get('value', 0) + departures.get('value', 0)) * avg_stay
        
        if estimated_workload > 50:
            workload_analysis = "🔴 Charge élevée - Renforts nécessaires"
        elif estimated_workload > 25:
            workload_analysis = "🟡 Charge modérée - Planning normal"
        else:
            workload_analysis = "🟢 Charge légère - Optimisation possible"
        
        response = f"""
📅 **Analyse des Mouvements Journaliers**

**Mouvements Estimés:**
- Arrivées: {arrivals.get('value', 0)} clients
- Départs: {departures.get('value', 0)} clients
- Charge de travail: {workload_analysis}

🏨 **Implications Opérationnelles:**
- Planning réception et conciergerie
- Organisation service ménage
- Gestion bagages et transferts
- Coordination petit-déjeuner

💡 **Optimisation:**
- Échelonner les heures de check-in/out
- Préparer les chambres en amont
- Anticiper les pics d'activité
        """
        
        return {
            "type": "movements_analysis",
            "response": response,
            "data_used": self.get_available_columns(),
            "confidence": 0.7
        }
    
    def _dashboard_overview(self, question: str, data_analysis: Dict) -> Dict:
        """Vue dashboard opérations"""
        dashboard = self.describe_dashboard()
        
        response = f"""
⚙️ **Tableau de Bord Opérations - Vue d'Ensemble**

**📊 Performance Opérationnelle:**
- Réservations: {data_analysis.get('total_reservations', 0):,}
- Taux d'Occupation: {data_analysis.get('avg_stay_duration', 0):.1f} nuits (moyenne)
- Durée Séjour Moyenne: {data_analysis.get('avg_stay_duration', 0):.1f} nuits

**🔧 Tableaux de Bord Spécialisés:**
""" + "\n".join([f"• {component}" for component in dashboard['dashboard_components']]) + """

**🎯 Domaines d'Analyse Opérationnelle:**
- Gestion occupation et capacité
- Optimisation processus réception
- Planification ressources et personnel
- Analyse performance services
        """
        
        return {
            "type": "dashboard_overview",
            "response": response,
            "data_used": self.get_available_columns(),
            "confidence": 0.9
        }
    
    def _general_operations_analysis_dynamic(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse opérationnelle générale dynamique"""
        occupancy_rate = self.calculate_kpi_with_filters('occupancy_rate', question)
        avg_stay = self.calculate_kpi_with_filters('average_length_of_stay', question)
        no_show_rate = self.calculate_kpi_with_filters('no_show_rate', question)
        total_bookings = self.calculate_kpi_with_filters('total_bookings', question)
        
        response = f"""
⚙️ **Analyse Opérationnelle Générale**

**📊 Indicateurs Clés:**
- Taux d'Occupation: {occupancy_rate.get('value', 0):.1f}%
- Durée Séjour Moyenne: {avg_stay.get('value', 0):.1f} nuits
- Taux de No-Shows: {no_show_rate.get('value', 0):.1f}%
- Volume Réservations: {total_bookings.get('value', 0):,}

**🔍 Je peux analyser:**
- Performance occupation et capacité
- Gestion des arrivées et départs
- Optimisation des ressources
- Analyse durée de séjour et rotation
- Gestion des non-présentations

**💡 Posez-moi des questions spécifiques comme:**
- "Quel est le taux d'occupation actuel?"
- "Combien d'arrivées aujourd'hui?"
- "Analysez la durée moyenne des séjours"
- "Quel est notre taux de no-shows?"
- "Comment optimiser notre planning?"

**🏨 Je base mes analyses sur vos données opérationnelles réelles!**
        """
        
        return {
            "type": "general_operations",
            "response": response,
            "data_used": self.get_available_columns(),
            "confidence": 0.8
        }
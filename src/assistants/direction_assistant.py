from .base_assistant import BaseAssistant
import pandas as pd
from typing import Dict

class DirectionAssistant(BaseAssistant):
    def __init__(self, data_path: str):
        super().__init__(data_path, "Direction")
    
    def _execute_kpi_calculation(self, kpi_name: str, data: pd.DataFrame):
        """Calcule les KPIs direction de manière dynamique avec données réelles"""
        try:
            if data.empty:
                return 0
                
            calculations = {
                'total_revenue': lambda: data['TotalAmount'].sum() if 'TotalAmount' in data.columns else 0,
                'total_bookings': lambda: len(data),
                'cancellation_rate': lambda: (data['IsCancelled'].sum() / len(data) * 100) if 'IsCancelled' in data.columns else 0,
                'average_revenue': lambda: data['TotalAmount'].mean() if 'TotalAmount' in data.columns else 0,
                'median_revenue': lambda: data['TotalAmount'].median() if 'TotalAmount' in data.columns else 0,
                'occupancy_rate': lambda: self._calculate_occupancy_rate(data),
                'revpar': lambda: self._calculate_revpar(data),
                'adr': lambda: self._calculate_adr(data),
                'revenue_growth': lambda: self._calculate_revenue_growth(data),
                'revenue_per_guest': lambda: self._calculate_revenue_per_guest(data),
                'market_penetration': lambda: self._calculate_market_penetration(data),
                'customer_acquisition_cost': lambda: self._calculate_cac(data),
                'lifetime_value': lambda: self._calculate_clv(data),
                'revenue_concentration': lambda: self._calculate_revenue_concentration(data),
                'seasonality_index': lambda: self._calculate_seasonality_index(data),
            }
            
            return calculations.get(kpi_name, lambda: 0)()
        except Exception as e:
            print(f"Erreur calcul KPI {kpi_name}: {e}")
            return 0
    
    def _calculate_occupancy_rate(self, data: pd.DataFrame) -> float:
        """Calcule le taux d'occupation"""
        if 'NbNights' not in data.columns:
            return (len(data) / 100) * 70  # Estimation
        
        total_room_nights = data['NbNights'].sum()
        available_rooms = self.dim_room_type['RoomsAvailable'].sum() if 'RoomsAvailable' in self.dim_room_type.columns else 100
        period_days = 30
        
        available_room_nights = available_rooms * period_days
        return (total_room_nights / available_room_nights * 100) if available_room_nights > 0 else 0
    
    def _calculate_revpar(self, data: pd.DataFrame) -> float:
        """Calcule le RevPAR"""
        if 'TotalAmount' not in data.columns or data.empty:
            return 0
        
        total_revenue = data['TotalAmount'].sum()
        available_rooms = self.dim_room_type['RoomsAvailable'].sum() if 'RoomsAvailable' in self.dim_room_type.columns else 100
        period_days = 30
        
        return total_revenue / (available_rooms * period_days) if available_rooms * period_days > 0 else 0
    
    def _calculate_revenue_growth(self, data: pd.DataFrame) -> float:
        """Calcule la croissance du revenu avec analyse temporelle précise"""
        if 'CheckInDate' not in data.columns or 'TotalAmount' not in data.columns:
            return 5.0  # Croissance estimée par défaut
        
        try:
            # Analyser les 6 derniers mois pour une tendance plus stable
            data_with_dates = data.dropna(subset=['CheckInDate', 'TotalAmount'])
            if len(data_with_dates) < 2:
                return 5.0
            
            # Grouper par mois
            monthly_revenue = data_with_dates.groupby(
                data_with_dates['CheckInDate'].dt.to_period('M')
            )['TotalAmount'].sum().tail(6)
            
            if len(monthly_revenue) < 2:
                return 5.0
            
            # Calculer la croissance moyenne sur les derniers mois
            growth_rates = []
            for i in range(1, len(monthly_revenue)):
                current = monthly_revenue.iloc[i]
                previous = monthly_revenue.iloc[i-1]
                if previous > 0:
                    growth = ((current - previous) / previous) * 100
                    growth_rates.append(growth)
            
            return sum(growth_rates) / len(growth_rates) if growth_rates else 5.0
        except:
            return 5.0
    
    def _calculate_adr(self, data: pd.DataFrame) -> float:
        """Calcule l'ADR (Average Daily Rate) précis"""
        if 'RoomRevenue' in data.columns and 'NbNights' in data.columns:
            total_room_revenue = data['RoomRevenue'].sum()
            total_nights = data['NbNights'].sum()
            return total_room_revenue / total_nights if total_nights > 0 else 0
        elif 'TotalAmount' in data.columns and 'NbNights' in data.columns:
            # Estimer que 80% du revenu provient des chambres
            total_room_revenue = data['TotalAmount'].sum() * 0.8
            total_nights = data['NbNights'].sum()
            return total_room_revenue / total_nights if total_nights > 0 else 0
        else:
            return data['TotalAmount'].mean() if 'TotalAmount' in data.columns else 0
    
    def _calculate_revenue_per_guest(self, data: pd.DataFrame) -> float:
        """Calcule le revenu par client"""
        if 'TotalAmount' not in data.columns:
            return 0
        
        # Compter les clients uniques
        unique_guests = data['GuestID'].nunique() if 'GuestID' in data.columns else len(data)
        total_revenue = data['TotalAmount'].sum()
        
        return total_revenue / unique_guests if unique_guests > 0 else 0
    
    def _calculate_market_penetration(self, data: pd.DataFrame) -> float:
        """Calcule la pénétration marché basée sur la diversité des nationalités"""
        if 'Nationality' not in data.columns:
            return 0
        
        unique_nationalities = data['Nationality'].nunique()
        # Score de pénétration basé sur la diversité (max 100 pour 50+ nationalités)
        return min(100, (unique_nationalities / 50) * 100)
    
    def _calculate_cac(self, data: pd.DataFrame) -> float:
        """Calcule le coût d'acquisition client (estimation)"""
        if 'BookingChannelID' not in data.columns or 'TotalAmount' not in data.columns:
            return 0
        
        # Estimation basée sur les canaux (les canaux online ont généralement un CAC plus élevé)
        online_channels = [3, 4]  # ONLINE (BOOKING), ONLINE (EXPEDIA)
        online_bookings = data[data['BookingChannelID'].isin(online_channels)]
        
        if len(online_bookings) > 0:
            # Estimation CAC online: 15% du revenu moyen
            avg_revenue = online_bookings['TotalAmount'].mean()
            return avg_revenue * 0.15
        else:
            # Estimation CAC direct: 5% du revenu moyen
            avg_revenue = data['TotalAmount'].mean()
            return avg_revenue * 0.05
    
    def _calculate_clv(self, data: pd.DataFrame) -> float:
        """Calcule la valeur vie client (Customer Lifetime Value)"""
        if 'TotalAmount' not in data.columns or 'GuestID' not in data.columns:
            return 0
        
        # Calculer la valeur moyenne par client
        guest_revenue = data.groupby('GuestID')['TotalAmount'].sum()
        avg_clv = guest_revenue.mean()
        
        # Ajuster selon la fréquence de visite
        if 'VisitFrequency' in data.columns:
            returning_guests = data[data['VisitFrequency'] == 'Returning']
            if len(returning_guests) > 0:
                returning_clv = returning_guests.groupby('GuestID')['TotalAmount'].sum().mean()
                return max(avg_clv, returning_clv)
        
        return avg_clv
    
    def _calculate_revenue_concentration(self, data: pd.DataFrame) -> float:
        """Calcule la concentration des revenus (indice de Herfindahl)"""
        if 'BookingChannelID' not in data.columns or 'TotalAmount' not in data.columns:
            return 0
        
        channel_revenue = data.groupby('BookingChannelID')['TotalAmount'].sum()
        total_revenue = channel_revenue.sum()
        
        if total_revenue == 0:
            return 0
        
        # Calculer l'indice de Herfindahl
        market_shares = (channel_revenue / total_revenue) ** 2
        hhi = market_shares.sum()
        
        # Convertir en pourcentage (0-100)
        return hhi * 100
    
    def _calculate_seasonality_index(self, data: pd.DataFrame) -> float:
        """Calcule l'indice de saisonnalité"""
        if 'CheckInDate' not in data.columns:
            return 0
        
        try:
            # Analyser la distribution mensuelle
            monthly_counts = data.groupby(data['CheckInDate'].dt.month).size()
            if len(monthly_counts) < 2:
                return 0
            
            # Calculer le coefficient de variation
            mean_count = monthly_counts.mean()
            std_count = monthly_counts.std()
            
            if mean_count == 0:
                return 0
            
            cv = std_count / mean_count
            # Convertir en indice de saisonnalité (0-100)
            return min(100, cv * 50)
        except:
            return 0
    
    def describe_dashboard(self) -> Dict:
        data_analysis = self.analyze_data_patterns()
        
        return {
            "domain": "Direction",
            "dashboard_components": [
                "🎯 Cartes KPI: Revenu total, Growth %, Taux occupation, RevPAR",
                "📈 Tendances revenu (Saisonnalité et croissance)",
                "🌍 Performance par nationalité et marché",
                "🔄 Répartition revenu par type réservation",
                "📊 Variation réservations par canal",
                "📊 Indice performance globale (Jauge synthèse)",
                "🗺️ Top marchés (Analyse géographique)"
            ],
            "current_data": data_analysis
        }
    
    def analyze_question(self, question: str) -> Dict:
        """Analyse stratégique basée sur les données réelles"""
        question_lower = question.lower()
        
        try:
            data_analysis = self.analyze_data_patterns()
            
            if any(word in question_lower for word in ['stratégie', 'global', 'performance', 'synthèse']):
                return self._analyze_strategic_performance_dynamic(question, data_analysis)
            elif any(word in question_lower for word in ['tendance', 'évolution', 'croissance']):
                return self._analyze_trends_dynamic(question, data_analysis)
            elif any(word in question_lower for word in ['marché', 'concurrent', 'position']):
                return self._analyze_market_position_dynamic(question, data_analysis)
            elif any(word in question_lower for word in ['dashboard', 'tableau', 'vue']):
                return self._dashboard_overview(question, data_analysis)
            else:
                return self._general_direction_analysis_dynamic(question, data_analysis)
                
        except Exception as e:
            return self.error_response(f"Erreur d'analyse stratégique: {str(e)}")
    
    def _analyze_strategic_performance_dynamic(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse stratégique dynamique des performances avec insights avancés"""
        total_revenue = self.calculate_kpi_with_filters('total_revenue', question)
        total_bookings = self.calculate_kpi_with_filters('total_bookings', question)
        occupancy_rate = self.calculate_kpi_with_filters('occupancy_rate', question)
        revpar = self.calculate_kpi_with_filters('revpar', question)
        adr = self.calculate_kpi_with_filters('adr', question)
        revenue_growth = self.calculate_kpi_with_filters('revenue_growth', question)
        cancellation_rate = self.calculate_kpi_with_filters('cancellation_rate', question)
        revenue_per_guest = self.calculate_kpi_with_filters('revenue_per_guest', question)
        market_penetration = self.calculate_kpi_with_filters('market_penetration', question)
        seasonality_index = self.calculate_kpi_with_filters('seasonality_index', question)
        
        # Calcul indice de performance synthétique amélioré
        performance_index = min(100, (
            (occupancy_rate.get('value', 0) / 80 * 20) +  # Poids 20%
            (revpar.get('value', 0) / 150 * 20) +         # Poids 20%
            (revenue_growth.get('value', 0) / 10 * 20) +  # Poids 20%
            ((100 - cancellation_rate.get('value', 0)) / 100 * 20) +  # Poids 20%
            (market_penetration.get('value', 0) / 100 * 20)  # Poids 20%
        ))
        
        # Analyse comparative avec benchmarks
        performance_assessment = "🟢 Excellente" if performance_index >= 80 else "🟡 Bonne" if performance_index >= 60 else "🔴 À améliorer"
        
        # Analyse des forces et faiblesses
        strengths = []
        weaknesses = []
        
        if occupancy_rate.get('value', 0) > 70:
            strengths.append("Taux d'occupation élevé")
        elif occupancy_rate.get('value', 0) < 50:
            weaknesses.append("Taux d'occupation faible")
        
        if revenue_growth.get('value', 0) > 5:
            strengths.append("Croissance revenue positive")
        elif revenue_growth.get('value', 0) < 0:
            weaknesses.append("Croissance revenue négative")
        
        if cancellation_rate.get('value', 0) < 10:
            strengths.append("Faible taux d'annulation")
        elif cancellation_rate.get('value', 0) > 20:
            weaknesses.append("Taux d'annulation élevé")
        
        if market_penetration.get('value', 0) > 60:
            strengths.append("Bonne pénétration marché")
        elif market_penetration.get('value', 0) < 30:
            weaknesses.append("Pénétration marché limitée")
        
        # Analyse saisonnière
        seasonality_analysis = ""
        if seasonality_index.get('value', 0) > 50:
            seasonality_analysis = f"\n🌤️ **Saisonnalité:** Forte ({seasonality_index.get('value', 0):.1f}/100) - Pic en mois {data_analysis.get('peak_month', 'N/A')}"
        else:
            seasonality_analysis = f"\n🌤️ **Saisonnalité:** Modérée ({seasonality_index.get('value', 0):.1f}/100) - Activité stable"
        
        response = f"""
🎯 **Vue Stratégique - Performance Globale**

**📊 Tableau de Bord Executive:**

**Performance Financière:**
- Revenu Total: {total_revenue.get('value', 0):,.2f} €
- Croissance Revenue: {revenue_growth.get('value', 0):+.1f}%
- Revenu par Client: {revenue_per_guest.get('value', 0):,.2f} €
- Volume d'Activité: {total_bookings.get('value', 0):,} réservations

**Indicateurs Opérationnels:**
- Taux d'Occupation: {occupancy_rate.get('value', 0):.1f}%
- RevPAR: {revpar.get('value', 0):.2f} €
- ADR: {adr.get('value', 0):.2f} €
- Taux d'Annulation: {cancellation_rate.get('value', 0):.1f}%

**📈 Indice de Performance Synthétique:**
- Score: {performance_index:.1f}/100
- Évaluation: {performance_assessment}

**🌍 Perspective Stratégique:**
- Pénétration Marché: {market_penetration.get('value', 0):.1f}/100
- Diversité Clients: {data_analysis.get('nationality_diversity', 0)} nationalités
- Canal Principal: {data_analysis.get('top_channel', 'N/A')}
- Période: {data_analysis.get('date_range', {}).get('min', 'N/A')} à {data_analysis.get('date_range', {}).get('max', 'N/A')}
{seasonality_analysis}

**💪 Forces Identifiées:**
{chr(10).join([f"- {strength}" for strength in strengths]) if strengths else "- Aucune force majeure identifiée"}

**⚠️ Points d'Amélioration:**
{chr(10).join([f"- {weakness}" for weakness in weaknesses]) if weaknesses else "- Aucun point critique identifié"}

💡 **Recommandations Stratégiques:**
- {"Capitaliser sur les forces identifiées" if strengths else "Renforcer les fondamentaux"}
- {"Traiter les faiblesses prioritaires" if weaknesses else "Maintenir la performance"}
- Optimiser l'allocation des ressources selon la saisonnalité
- Développer la pénétration marché dans les segments sous-exploités
        """
        
        return {
            "type": "strategic_analysis",
            "response": response,
            "data_used": self.get_available_columns(),
            "confidence": 0.9
        }
    
    def _analyze_trends_dynamic(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse dynamique des tendances"""
        revenue_growth = self.calculate_kpi_with_filters('revenue_growth', question)
        
        # Analyse des tendances mensuelles si possible
        trend_analysis = ""
        if not self.fact_reservation.empty and 'CheckInDate' in self.fact_reservation.columns and 'TotalAmount' in self.fact_reservation.columns:
            try:
                monthly_trends = self.fact_reservation.groupby(
                    self.fact_reservation['CheckInDate'].dt.to_period('M')
                )['TotalAmount'].sum().tail(6)
                
                if len(monthly_trends) > 1:
                    trends = []
                    prev_revenue = None
                    for period, revenue in monthly_trends.items():
                        if prev_revenue is not None:
                            growth = ((revenue - prev_revenue) / prev_revenue * 100) if prev_revenue > 0 else 0
                            trend_icon = "📈" if growth > 0 else "📉" if growth < 0 else "➡️"
                            trends.append(f"- {period.strftime('%b %Y')}: {revenue:,.0f} € ({growth:+.1f}%) {trend_icon}")
                        else:
                            trends.append(f"- {period.strftime('%b %Y')}: {revenue:,.0f} €")
                        prev_revenue = revenue
                    
                    trend_analysis = "\n📅 **Évolution mensuelle:**\n" + "\n".join(trends)
            except:
                pass
        
        # Analyse saisonnière
        seasonal_analysis = ""
        if not self.fact_reservation.empty and 'CheckInDate' in self.fact_reservation.columns:
            try:
                seasonal_pattern = self.fact_reservation.groupby(
                    self.fact_reservation['CheckInDate'].dt.month
                )['TotalAmount'].mean()
                peak_month = seasonal_pattern.idxmax()
                low_month = seasonal_pattern.idxmin()
                
                month_names = {
                    1: 'Janvier', 2: 'Février', 3: 'Mars', 4: 'Avril',
                    5: 'Mai', 6: 'Juin', 7: 'Juillet', 8: 'Août',
                    9: 'Septembre', 10: 'Octobre', 11: 'Novembre', 12: 'Décembre'
                }
                
                seasonal_analysis = f"\n🌤️ **Saisonnalité:** Pic en {month_names.get(peak_month, 'N/A')}, Basse saison en {month_names.get(low_month, 'N/A')}"
            except:
                pass
        
        response = f"""
📈 **Analyse des Tendances Stratégiques**

**Croissance Actuelle:** {revenue_growth.get('value', 0):+.1f}%
{trend_analysis}
{seasonal_analysis}

**🔍 Insights Clés:**
- Tendance { "positive" if revenue_growth.get('value', 0) > 0 else "négative" if revenue_growth.get('value', 0) < 0 else "stable" }
- Saisonnalité marquée identifiée
- Potentiel d'optimisation saisonnière

💡 **Recommandations Stratégiques:**
- Ajuster la stratégie tarifaire selon la saisonnalité
- Développer offres pour périodes creuses
- Capitaliser sur les périodes de forte demande
        """
        
        return {
            "type": "trend_analysis",
            "response": response.strip(),
            "data_used": self.get_available_columns(),
            "confidence": 0.8
        }
    
    def _analyze_market_position_dynamic(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse dynamique de la position marché"""
        total_revenue = self.calculate_kpi_with_filters('total_revenue', question)
        avg_revenue = self.calculate_kpi_with_filters('average_revenue', question)
        occupancy_rate = self.calculate_kpi_with_filters('occupancy_rate', question)
        
        # Analyse par canal si disponible
        channel_market_analysis = ""
        if not self.dim_booking_channel.empty and not self.fact_reservation.empty:
            try:
                channel_mix = self.fact_reservation.merge(
                    self.dim_booking_channel,
                    on='BookingChannelID',
                    how='left'
                ).groupby('ChannelName')['TotalAmount'].sum().nlargest(5)
                
                if not channel_mix.empty:
                    total_channel_revenue = channel_mix.sum()
                    channel_details = []
                    for channel, revenue in channel_mix.items():
                        share = (revenue / total_channel_revenue * 100) if total_channel_revenue > 0 else 0
                        channel_details.append(f"- {channel}: {share:.1f}%")
                    
                    channel_market_analysis = "\n📮 **Mix Canaux:**\n" + "\n".join(channel_details)
            except:
                pass
        
        # Analyse segments clients
        segment_analysis = ""
        if not self.dim_guest_info.empty and 'Nationality' in self.dim_guest_info.columns:
            try:
                top_segments = self.dim_guest_info['Nationality'].value_counts().head(3)
                if not top_segments.empty:
                    segment_analysis = "\n🌍 **Top Marchés:**\n" + "\n".join(
                        [f"- {segment}: {count} clients" for segment, count in top_segments.items()]
                    )
            except:
                pass
        
        response = f"""
🌍 **Analyse Positionnement Marché**

**Performance Globale:**
- Chiffre d'Affaires: {total_revenue.get('value', 0):,.0f} €
- Panier Moyen: {avg_revenue.get('value', 0):,.0f} €
- Taux d'Occupation: {occupancy_rate.get('value', 0):.1f}%
{channel_market_analysis}
{segment_analysis}

**🎯 Positionnement Stratégique:**
- Pénétration marché: { "Élevée" if occupancy_rate.get('value', 0) > 70 else "Moyenne" if occupancy_rate.get('value', 0) > 50 else "À développer" }
- Mix canaux: { "Diversifié" if channel_market_analysis else "À analyser" }
- Portefeuille clients: { "International" if segment_analysis else "À développer" }

💡 **Recommandations Marché:**
- Consolider les canaux performants
- Développer les marchés émergents
- Optimiser le positionnement tarifaire
        """
        
        return {
            "type": "market_analysis",
            "response": response.strip(),
            "data_used": self.get_available_columns(),
            "confidence": 0.8
        }
    
    def _dashboard_overview(self, question: str, data_analysis: Dict) -> Dict:
        """Vue dashboard direction"""
        dashboard = self.describe_dashboard()
        
        response = f"""
👔 **Tableau de Bord Direction - Vue Executive**

**📊 Synthèse Performance:**
- Réservations: {data_analysis.get('total_reservations', 0):,}
- Revenu Total: {data_analysis.get('total_revenue', 0):,.0f} €
- Période: {data_analysis.get('date_range', {}).get('min', 'N/A')} à {data_analysis.get('date_range', {}).get('max', 'N/A')}

**🎯 Tableaux de Bord Spécialisés:**
""" + "\n".join([f"• {component}" for component in dashboard['dashboard_components']]) + """

**🔍 Domaines d'Analyse Stratégique:**
- Performance globale et indicateurs executive
- Tendances marché et positionnement concurrentiel
- Analyse rentabilité et optimisation stratégique
- Planification développement et expansion
        """
        
        return {
            "type": "dashboard_overview",
            "response": response,
            "data_used": self.get_available_columns(),
            "confidence": 0.9
        }
    
    def _general_direction_analysis_dynamic(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse direction générale dynamique"""
        total_revenue = self.calculate_kpi_with_filters('total_revenue', question)
        total_bookings = self.calculate_kpi_with_filters('total_bookings', question)
        revenue_growth = self.calculate_kpi_with_filters('revenue_growth', question)
        
        response = f"""
👔 **Analyse Direction et Stratégie**

**📊 Vue Executive Globale:**
- Chiffre d'Affaires: {total_revenue.get('value', 0):,.0f} €
- Volume d'Activité: {total_bookings.get('value', 0):,} réservations
- Croissance: {revenue_growth.get('value', 0):+.1f}%

**🎯 Je peux analyser:**
- Performance globale de l'hôtel
- Indicateurs executive et tableaux de bord
- Analyse comparative et benchmarking
- Tendances stratégiques et prévisions
- Positionnement marché et concurrentiel

**💡 Posez-moi des questions stratégiques comme:**
- "Quelle est la performance globale?"
- "Analysez les tendances stratégiques"
- "Comparaison avec l'année dernière"
- "Quelle est notre position sur le marché?"
- "Quelles sont nos perspectives de croissance?"

**📈 Je base mes analyses sur vos données réelles pour une vision stratégique complète!**
        """
        
        return {
            "type": "general_direction",
            "response": response,
            "data_used": self.get_available_columns(),
            "confidence": 0.8
        }
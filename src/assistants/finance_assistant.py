from .base_assistant import BaseAssistant
import pandas as pd
from typing import Dict

class FinanceAssistant(BaseAssistant):
    def __init__(self, data_path: str):
        super().__init__(data_path, "Finance")
    
    def _execute_kpi_calculation(self, kpi_name: str, data: pd.DataFrame):
        """Calcule les KPIs financiers de manière dynamique avec données réelles"""
        try:
            if data.empty:
                return 0
                
            calculations = {
                'total_revenue': lambda: data['TotalAmount'].sum() if 'TotalAmount' in data.columns else 0,
                'room_revenue': lambda: data['RoomRevenue'].sum() if 'RoomRevenue' in data.columns else data['TotalAmount'].sum() * 0.8,
                'average_revenue': lambda: data['TotalAmount'].mean() if 'TotalAmount' in data.columns else 0,
                'median_revenue': lambda: data['TotalAmount'].median() if 'TotalAmount' in data.columns else 0,
                'revenue_std': lambda: data['TotalAmount'].std() if 'TotalAmount' in data.columns else 0,
                'total_bookings': lambda: len(data),
                'cancellation_rate': lambda: (data['IsCancelled'].sum() / len(data) * 100) if 'IsCancelled' in data.columns else 0,
                'revenue_lost': lambda: data[data['IsCancelled'] == 1]['TotalAmount'].sum() if 'IsCancelled' in data.columns and 'TotalAmount' in data.columns else 0,
                'net_profit': lambda: (data['TotalAmount'].sum() - data['OperatingCosts'].sum()) if 'OperatingCosts' in data.columns else data['TotalAmount'].sum() * 0.4,
                'gross_profit_margin': lambda: ((data['TotalAmount'].sum() - data['OperatingCosts'].sum()) / data['TotalAmount'].sum() * 100) if 'OperatingCosts' in data.columns and data['TotalAmount'].sum() > 0 else 40.0,
                'revpar': lambda: self._calculate_revpar(data),
                'adr': lambda: self._calculate_adr(data),
                'occupied_room_nights': lambda: data['NbNights'].sum() if 'NbNights' in data.columns else len(data) * 2,
                'opex_ratio': lambda: (data['OperatingCosts'].sum() / data['TotalAmount'].sum() * 100) if 'OperatingCosts' in data.columns and data['TotalAmount'].sum() > 0 else 60.0,
                'revenue_per_night': lambda: self._calculate_revenue_per_night(data),
                'profit_per_booking': lambda: self._calculate_profit_per_booking(data),
                'revenue_concentration': lambda: self._calculate_revenue_concentration(data),
                'cost_efficiency': lambda: self._calculate_cost_efficiency(data),
                'revenue_growth_rate': lambda: self._calculate_revenue_growth_rate(data),
                'break_even_occupancy': lambda: self._calculate_break_even_occupancy(data),
                'revenue_yield': lambda: self._calculate_revenue_yield(data),
            }
            
            return calculations.get(kpi_name, lambda: 0)()
        except Exception as e:
            print(f"Erreur calcul KPI {kpi_name}: {e}")
            return 0
    
    def _calculate_revpar(self, data: pd.DataFrame) -> float:
        """Calcule le RevPAR précis"""
        if 'RoomRevenue' not in data.columns or data.empty:
            return data['TotalAmount'].mean() * 0.8 if 'TotalAmount' in data.columns else 0
        
        total_room_revenue = data['RoomRevenue'].sum()
        total_room_nights = data['NbNights'].sum() if 'NbNights' in data.columns else len(data) * 2
        
        if total_room_nights == 0:
            return 0
        
        available_rooms = self.dim_room_type['RoomsAvailable'].sum() if 'RoomsAvailable' in self.dim_room_type.columns else 100
        available_room_nights = available_rooms * 30
        
        return total_room_revenue / available_room_nights if available_room_nights > 0 else 0
    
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
    
    def _calculate_revenue_per_night(self, data: pd.DataFrame) -> float:
        """Calcule le revenu par nuit"""
        if 'TotalAmount' not in data.columns or 'NbNights' not in data.columns:
            return 0
        
        total_revenue = data['TotalAmount'].sum()
        total_nights = data['NbNights'].sum()
        
        return total_revenue / total_nights if total_nights > 0 else 0
    
    def _calculate_profit_per_booking(self, data: pd.DataFrame) -> float:
        """Calcule le profit par réservation"""
        if 'TotalAmount' not in data.columns:
            return 0
        
        total_revenue = data['TotalAmount'].sum()
        total_costs = data['OperatingCosts'].sum() if 'OperatingCosts' in data.columns else total_revenue * 0.6
        total_bookings = len(data)
        
        profit = total_revenue - total_costs
        return profit / total_bookings if total_bookings > 0 else 0
    
    def _calculate_revenue_concentration(self, data: pd.DataFrame) -> float:
        """Calcule la concentration des revenus par canal"""
        if 'BookingChannelID' not in data.columns or 'TotalAmount' not in data.columns:
            return 0
        
        channel_revenue = data.groupby('BookingChannelID')['TotalAmount'].sum()
        total_revenue = channel_revenue.sum()
        
        if total_revenue == 0:
            return 0
        
        # Calculer l'indice de Herfindahl
        market_shares = (channel_revenue / total_revenue) ** 2
        hhi = market_shares.sum()
        
        return hhi * 100
    
    def _calculate_cost_efficiency(self, data: pd.DataFrame) -> float:
        """Calcule l'efficacité des coûts"""
        if 'TotalAmount' not in data.columns:
            return 0
        
        total_revenue = data['TotalAmount'].sum()
        total_costs = data['OperatingCosts'].sum() if 'OperatingCosts' in data.columns else total_revenue * 0.6
        
        if total_costs == 0:
            return 0
        
        # Ratio revenu/coût (plus élevé = plus efficace)
        efficiency_ratio = total_revenue / total_costs
        return min(100, efficiency_ratio * 20)  # Normaliser sur 100
    
    def _calculate_revenue_growth_rate(self, data: pd.DataFrame) -> float:
        """Calcule le taux de croissance des revenus"""
        if 'CheckInDate' not in data.columns or 'TotalAmount' not in data.columns:
            return 0
        
        try:
            # Analyser les 6 derniers mois
            data_with_dates = data.dropna(subset=['CheckInDate', 'TotalAmount'])
            if len(data_with_dates) < 2:
                return 0
            
            monthly_revenue = data_with_dates.groupby(
                data_with_dates['CheckInDate'].dt.to_period('M')
            )['TotalAmount'].sum().tail(6)
            
            if len(monthly_revenue) < 2:
                return 0
            
            # Calculer la croissance moyenne
            growth_rates = []
            for i in range(1, len(monthly_revenue)):
                current = monthly_revenue.iloc[i]
                previous = monthly_revenue.iloc[i-1]
                if previous > 0:
                    growth = ((current - previous) / previous) * 100
                    growth_rates.append(growth)
            
            return sum(growth_rates) / len(growth_rates) if growth_rates else 0
        except:
            return 0
    
    def _calculate_break_even_occupancy(self, data: pd.DataFrame) -> float:
        """Calcule le taux d'occupation de seuil de rentabilité"""
        if 'TotalAmount' not in data.columns:
            return 0
        
        # Estimation des coûts fixes (30% du revenu total)
        total_revenue = data['TotalAmount'].sum()
        fixed_costs = total_revenue * 0.3
        
        # Revenu moyen par nuit
        avg_revenue_per_night = data['TotalAmount'].mean()
        
        # Nombre de chambres disponibles
        available_rooms = self.dim_room_type['RoomsAvailable'].sum() if 'RoomsAvailable' in self.dim_room_type.columns else 100
        
        # Calcul du seuil de rentabilité
        if avg_revenue_per_night > 0 and available_rooms > 0:
            break_even_nights = fixed_costs / avg_revenue_per_night
            break_even_occupancy = (break_even_nights / (available_rooms * 30)) * 100
            return min(100, break_even_occupancy)
        
        return 0
    
    def _calculate_revenue_yield(self, data: pd.DataFrame) -> float:
        """Calcule le yield des revenus"""
        if 'TotalAmount' not in data.columns or 'NbNights' not in data.columns:
            return 0
        
        # Calculer le revenu potentiel maximum
        total_nights = data['NbNights'].sum()
        max_revenue_per_night = data['TotalAmount'].max()
        available_rooms = self.dim_room_type['RoomsAvailable'].sum() if 'RoomsAvailable' in self.dim_room_type.columns else 100
        
        potential_revenue = max_revenue_per_night * available_rooms * 30
        actual_revenue = data['TotalAmount'].sum()
        
        if potential_revenue > 0:
            yield_rate = (actual_revenue / potential_revenue) * 100
            return min(100, yield_rate)
        
        return 0
    
    def describe_dashboard(self) -> Dict:
        data_analysis = self.analyze_data_patterns()
        
        return {
            "domain": "Finance",
            "dashboard_components": [
                "📊 Cartes KPI: Revenue Total, COGS, Gross Profit, Net Profit, ADR, ARPR, RevPAR",
                "📈 Prévision sur 90 jours",
                "🎯 Taux d'annulation vs objectif (Jauge)",
                "💸 Pertes de revenu mensuelles par statut d'annulation",
                "🔄 Répartition du revenu par canal (Diagramme en anneau)",
                "📉 Évolution des coûts additionnels par service",
                "👥 Top clients fidèles (Tableau avec montant et fidélité)"
            ],
            "current_data": data_analysis
        }
    
    def analyze_question(self, question: str) -> Dict:
        """Analyse dynamique basée sur les données réelles"""
        question_lower = question.lower()
        
        try:
            # ANALYSE DYNAMIQUE DES DONNÉES
            data_analysis = self.analyze_data_patterns()
            
            if any(word in question_lower for word in ['revenu', 'chiffre', 'ca', 'recette']):
                return self._analyze_revenue_dynamic(question, data_analysis)
            elif any(word in question_lower for word in ['profit', 'marge', 'rentabilité']):
                return self._analyze_profitability_dynamic(question, data_analysis)
            elif any(word in question_lower for word in ['revpar', 'adr', 'occupation']):
                return self._analyze_metrics_dynamic(question, data_analysis)
            elif any(word in question_lower for word in ['annulation', 'annulé', 'perte']):
                return self._analyze_cancellations_dynamic(question)
            elif any(word in question_lower for word in ['dashboard', 'tableau', 'vue']):
                return self._dashboard_overview(question, data_analysis)
            elif any(word in question_lower for word in ['kpi', 'indicateur']):
                return self._analyze_kpis_dynamic(question, data_analysis)
            else:
                return self._general_finance_analysis_dynamic(question, data_analysis)
                
        except Exception as e:
            return self.error_response(f"Erreur d'analyse financière: {str(e)}")
    
    def _analyze_revenue_dynamic(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse dynamique des revenus"""
        total_revenue = self.calculate_kpi_with_filters('total_revenue', question)
        avg_revenue = self.calculate_kpi_with_filters('average_revenue', question)
        total_bookings = self.calculate_kpi_with_filters('total_bookings', question)
        room_revenue = self.calculate_kpi_with_filters('room_revenue', question)
        
        # Analyse par période si possible
        period_analysis = ""
        if not self.fact_reservation.empty and 'CheckInDate' in self.fact_reservation.columns and 'TotalAmount' in self.fact_reservation.columns:
            try:
                monthly_revenue = self.fact_reservation.groupby(
                    self.fact_reservation['CheckInDate'].dt.to_period('M')
                )['TotalAmount'].sum().tail(6)
                if not monthly_revenue.empty:
                    period_analysis = "\n📅 **Évolution des 6 derniers mois:**\n" + "\n".join(
                        [f"- {period.strftime('%b %Y')}: {revenue:,.0f} €" for period, revenue in monthly_revenue.items()]
                    )
            except:
                pass
        
        # Analyse par canal si disponible
        channel_analysis = ""
        if not self.dim_booking_channel.empty and not self.fact_reservation.empty:
            try:
                channel_revenue = self.fact_reservation.merge(
                    self.dim_booking_channel, 
                    on='BookingChannelID', 
                    how='left'
                ).groupby('ChannelName')['TotalAmount'].sum().nlargest(3)
                if not channel_revenue.empty:
                    channel_analysis = "\n📮 **Top 3 canaux par revenu:**\n" + "\n".join(
                        [f"- {channel}: {revenue:,.0f} €" for channel, revenue in channel_revenue.items()]
                    )
            except:
                pass
        
        response = f"""
💰 **Analyse Financière - Revenus**

**Chiffre d'Affaires:**
- Revenu Total: {total_revenue.get('value', 0):,.2f} €
- Revenu Chambres: {room_revenue.get('value', 0):,.2f} €
- Nombre Réservations: {total_bookings.get('value', 0):,}
- Panier Moyen: {avg_revenue.get('value', 0):,.2f} €
{period_analysis}
{channel_analysis}

💡 **Recommandations:**
- Analyser les canaux les plus rentables
- Optimiser la politique tarifaire
- Développer les services à forte marge
        """
        
        return {
            "type": "revenue_analysis",
            "response": response.strip(),
            "data_used": self.get_available_columns(),
            "confidence": 0.9
        }
    
    def _analyze_profitability_dynamic(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse dynamique de la rentabilité avec insights avancés"""
        total_revenue = self.calculate_kpi_with_filters('total_revenue', question)
        net_profit = self.calculate_kpi_with_filters('net_profit', question)
        profit_margin = self.calculate_kpi_with_filters('gross_profit_margin', question)
        opex_ratio = self.calculate_kpi_with_filters('opex_ratio', question)
        revenue_lost = self.calculate_kpi_with_filters('revenue_lost', question)
        cost_efficiency = self.calculate_kpi_with_filters('cost_efficiency', question)
        profit_per_booking = self.calculate_kpi_with_filters('profit_per_booking', question)
        break_even_occupancy = self.calculate_kpi_with_filters('break_even_occupancy', question)
        revenue_yield = self.calculate_kpi_with_filters('revenue_yield', question)
        
        # Analyse de la santé financière
        financial_health_score = min(100, (
            (profit_margin.get('value', 0) / 50 * 30) +  # Poids 30%
            (cost_efficiency.get('value', 0) / 100 * 25) +  # Poids 25%
            ((100 - opex_ratio.get('value', 0)) / 100 * 25) +  # Poids 25%
            (revenue_yield.get('value', 0) / 100 * 20)  # Poids 20%
        ))
        
        health_assessment = "🟢 Excellente" if financial_health_score >= 80 else "🟡 Bonne" if financial_health_score >= 60 else "🔴 À améliorer"
        
        # Analyse des canaux les plus rentables
        channel_profitability = ""
        if not self.dim_booking_channel.empty and not self.fact_reservation.empty:
            try:
                channel_analysis = self.fact_reservation.merge(
                    self.dim_booking_channel,
                    on='BookingChannelID',
                    how='left'
                )
                
                channel_profits = channel_analysis.groupby('Booking Channel').agg({
                    'TotalAmount': 'sum',
                    'OperatingCosts': 'sum',
                    'ReservationID': 'count'
                }).reset_index()
                
                channel_profits['Profit'] = channel_profits['TotalAmount'] - channel_profits['OperatingCosts']
                channel_profits['ProfitMargin'] = (channel_profits['Profit'] / channel_profits['TotalAmount'] * 100).fillna(0)
                channel_profits['ProfitPerBooking'] = channel_profits['Profit'] / channel_profits['ReservationID']
                
                top_profitable = channel_profits.nlargest(3, 'ProfitMargin')
                if not top_profitable.empty:
                    channel_profitability = "\n📮 **Canaux les plus rentables:**\n" + "\n".join(
                        [f"- {row['Booking Channel']}: {row['ProfitMargin']:.1f}% marge, {row['ProfitPerBooking']:.0f} €/résa" 
                         for _, row in top_profitable.iterrows()]
                    )
            except:
                pass
        
        # Analyse des types de chambres les plus rentables
        room_profitability = ""
        if not self.dim_room_type.empty and not self.fact_reservation.empty:
            try:
                room_analysis = self.fact_reservation.merge(
                    self.dim_room_type,
                    on='RoomTypeID',
                    how='left'
                )
                
                room_profits = room_analysis.groupby('Room Type').agg({
                    'TotalAmount': 'mean',
                    'OperatingCosts': 'mean',
                    'ReservationID': 'count'
                }).reset_index()
                
                room_profits['Profit'] = room_profits['TotalAmount'] - room_profits['OperatingCosts']
                room_profits['ProfitMargin'] = (room_profits['Profit'] / room_profits['TotalAmount'] * 100).fillna(0)
                
                top_room_profitable = room_profits.nlargest(3, 'ProfitMargin')
                if not top_room_profitable.empty:
                    room_profitability = "\n🛏️ **Types de chambres les plus rentables:**\n" + "\n".join(
                        [f"- {row['Room Type']}: {row['ProfitMargin']:.1f}% marge, {row['Profit']:.0f} € profit moyen" 
                         for _, row in top_room_profitable.iterrows()]
                    )
            except:
                pass
        
        response = f"""
💸 **Analyse de Rentabilité Avancée**

**Performance Financière:**
- Revenu Total: {total_revenue.get('value', 0):,.2f} €
- Profit Net: {net_profit.get('value', 0):,.2f} €
- Marge Brute: {profit_margin.get('value', 0):.1f}%
- Ratio OPEX: {opex_ratio.get('value', 0):.1f}%
- Profit par Réservation: {profit_per_booking.get('value', 0):,.2f} €

**Efficacité Opérationnelle:**
- Score Efficacité Coûts: {cost_efficiency.get('value', 0):.1f}/100
- Yield Revenus: {revenue_yield.get('value', 0):.1f}%
- Seuil Rentabilité: {break_even_occupancy.get('value', 0):.1f}% occupation
- Score Santé Financière: {financial_health_score:.1f}/100 ({health_assessment})

**Impact des Annulations:**
- Revenu perdu: {revenue_lost.get('value', 0):,.2f} €
- Impact sur marge: {(revenue_lost.get('value', 0) / total_revenue.get('value', 1) * 100):.1f}%
{channel_profitability}
{room_profitability}

**📊 Recommandations Financières:**
- {"Maintenir l'excellente rentabilité" if financial_health_score >= 80 else "Améliorer l'efficacité opérationnelle"}
- Réduire les coûts OPEX de {max(0, opex_ratio.get('value', 0) - 55):.1f}% pour atteindre l'objectif de 55%
- Optimiser le mix de services selon la rentabilité par canal
- Développer les segments les plus rentables
        """
        
        return {
            "type": "profitability_analysis",
            "response": response,
            "data_used": self.get_available_columns(),
            "confidence": 0.9
        }
    
    def _analyze_metrics_dynamic(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse dynamique des métriques"""
        revpar = self.calculate_kpi_with_filters('revpar', question)
        adr = self.calculate_kpi_with_filters('adr', question)
        occupancy_nights = self.calculate_kpi_with_filters('occupied_room_nights', question)
        avg_stay = data_analysis.get('avg_stay_duration', 0)
        
        # Analyse des types de chambres si disponible
        room_type_analysis = ""
        if not self.dim_room_type.empty and not self.fact_reservation.empty:
            try:
                room_performance = self.fact_reservation.merge(
                    self.dim_room_type,
                    on='RoomTypeID',
                    how='left'
                ).groupby('RoomTypeName')['TotalAmount'].mean().nlargest(3)
                if not room_performance.empty:
                    room_type_analysis = "\n🛏️ **Performance par type de chambre:**\n" + "\n".join(
                        [f"- {room_type}: {revenue:,.0f} € (moyenne)" for room_type, revenue in room_performance.items()]
                    )
            except:
                pass
        
        response = f"""
📊 **Indicateurs de Performance Hôtelière**

**Métriques Clés:**
- RevPAR: {revpar.get('value', 0):.2f} €
- ADR: {adr.get('value', 0):.2f} €
- Nuits occupées: {occupancy_nights.get('value', 0):,}
- Durée séjour moyenne: {avg_stay:.1f} nuits
{room_type_analysis}

📈 **Interprétation:**
- RevPAR élevé = bonne performance globale
- ADR élevé = politique tarifaire efficace
- Nuits occupées = volume d'activité

💡 **Optimisation:**
- Augmenter l'occupation pour améliorer le RevPAR
- Ajuster les tarifs selon la demande
- Cibler les périodes de faible occupation
        """
        
        return {
            "type": "metrics_analysis",
            "response": response.strip(),
            "data_used": self.get_available_columns(),
            "confidence": 0.9
        }
    
    def _analyze_cancellations_dynamic(self, question: str) -> Dict:
        """Analyse dynamique des annulations"""
        cancellation_rate = self.calculate_kpi_with_filters('cancellation_rate', question)
        revenue_lost = self.calculate_kpi_with_filters('revenue_lost', question)
        total_bookings = self.calculate_kpi_with_filters('total_bookings', question)
        
        cancelled_bookings = int((cancellation_rate.get('value', 0) / 100) * total_bookings.get('value', 0))
        
        # Analyse par canal si disponible
        channel_cancellation_analysis = ""
        if not self.dim_booking_channel.empty and not self.fact_reservation.empty:
            try:
                channel_cancellations = self.fact_reservation.merge(
                    self.dim_booking_channel,
                    on='BookingChannelID',
                    how='left'
                )
                if 'IsCancelled' in channel_cancellations.columns:
                    cancellation_by_channel = channel_cancellations.groupby('ChannelName')['IsCancelled'].mean().nlargest(3) * 100
                    if not cancellation_by_channel.empty:
                        channel_cancellation_analysis = "\n📮 **Taux d'annulation par canal:**\n" + "\n".join(
                            [f"- {channel}: {rate:.1f}%" for channel, rate in cancellation_by_channel.items()]
                        )
            except:
                pass
        
        response = f"""
❌ **Analyse des Annulations**

**Impact Financier:**
- Taux d'Annulation: {cancellation_rate.get('value', 0):.1f}%
- Revenu Perdu: {revenue_lost.get('value', 0):,.2f} €
- Réservations Annulées: {cancelled_bookings} sur {total_bookings.get('value', 0):,} total
{channel_cancellation_analysis}

📊 **Impact:**
- Perte financière significative
- Impact sur la planification des ressources
- Potentiel de récupération via surbooking

💡 **Actions Correctives:**
- Analyser les causes d'annulation par canal
- Revoir la politique d'annulation et les pénalités
- Améliorer la communication pré-séjour
- Mettre en place un programme de fidélisation
        """
        
        return {
            "type": "cancellation_analysis",
            "response": response.strip(),
            "data_used": self.get_available_columns(),
            "confidence": 0.9
        }
    
    def _analyze_kpis_dynamic(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse dynamique des KPIs"""
        kpis = [
            ('total_revenue', 'Revenu Total'),
            ('net_profit', 'Profit Net'),
            ('gross_profit_margin', 'Marge Brute'),
            ('revpar', 'RevPAR'),
            ('adr', 'ADR'),
            ('cancellation_rate', 'Taux Annulation'),
            ('opex_ratio', 'Ratio OPEX')
        ]
        
        kpi_values = []
        for kpi_code, kpi_name in kpis:
            value = self.calculate_kpi_with_filters(kpi_code, question)
            kpi_values.append((kpi_name, value.get('value', 0)))
        
        kpi_details = "\n".join([f"- {name}: {value:,.2f}" + ("%" if "Marge" in name or "Taux" in name or "Ratio" in name else " €") 
                               for name, value in kpi_values])
        
        response = f"""
📈 **KPIs Financiers Principaux**

**Indicateurs de Performance:**
{kpi_details}

💡 **Interprétation:**
Ces indicateurs mesurent la performance financière de l'hôtel sur différentes dimensions.

🔍 **Pour des analyses détaillées:**
- Demandez des valeurs spécifiques par période
- Comparez avec d'autres périodes
- Analysez par canal ou type de chambre
        """
        
        return {
            "type": "kpi_overview",
            "response": response,
            "data_used": self.get_available_columns(),
            "confidence": 0.8
        }
    
    def _dashboard_overview(self, question: str, data_analysis: Dict) -> Dict:
        """Vue dashboard complète"""
        dashboard = self.describe_dashboard()
        
        response = f"""
🎯 **Tableau de Bord Finance - Vue d'Ensemble**

{dashboard['current_data']}

**Composants du Dashboard:**
""" + "\n".join([f"• {component}" for component in dashboard['dashboard_components']]) + """

📊 **Données Analysées:**
""" + "\n".join(self.get_available_columns())
        
        return {
            "type": "dashboard_overview",
            "response": response,
            "data_used": self.get_available_columns(),
            "confidence": 0.9
        }
    
    def _general_finance_analysis_dynamic(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse financière générale dynamique"""
        total_revenue = self.calculate_kpi_with_filters('total_revenue', question)
        total_bookings = self.calculate_kpi_with_filters('total_bookings', question)
        avg_revenue = self.calculate_kpi_with_filters('average_revenue', question)
        cancellation_rate = self.calculate_kpi_with_filters('cancellation_rate', question)
        
        response = f"""
💼 **Analyse Financière Générale**

**📊 Performance Globale:**
- Revenu Total: {total_revenue.get('value', 0):,.2f} €
- Volume Réservations: {total_bookings.get('value', 0):,}
- Panier Moyen: {avg_revenue.get('value', 0):,.2f} €
- Taux d'Annulation: {cancellation_rate.get('value', 0):.1f}%

**🔍 Domaines d'Analyse Disponibles:**
- Revenus et chiffre d'affaires
- Rentabilité et marges
- Indicateurs de performance (RevPAR, ADR)
- Analyse des annulations
- Performance par canal et type de chambre

**💡 Posez-moi des questions spécifiques comme:**
- "Quel est le revenu du dernier trimestre?"
- "Quelle est la marge nette actuelle?"
- "Comparez le RevPAR avec l'année dernière"
- "Analysez les annulations par canal"

**📈 Je base mes analyses sur vos données réelles pour des insights actionnables!**
        """
        
        return {
            "type": "general_finance",
            "response": response,
            "data_used": self.get_available_columns(),
            "confidence": 0.8
        }
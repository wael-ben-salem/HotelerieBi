from .base_assistant import BaseAssistant
import pandas as pd
from typing import Dict

class MarketingAssistant(BaseAssistant):
    def __init__(self, data_path: str):
        super().__init__(data_path, "Marketing")
    
    def _execute_kpi_calculation(self, kpi_name: str, data: pd.DataFrame):
        """Calcule les KPIs marketing de manière dynamique avec données réelles"""
        try:
            if data.empty:
                return 0
                
            calculations = {
                'bookings_count': lambda: len(data),
                'cancellation_rate': lambda: (data['IsCancelled'].sum() / len(data) * 100) if 'IsCancelled' in data.columns else 0,
                'total_revenue': lambda: data['TotalAmount'].sum() if 'TotalAmount' in data.columns else 0,
                'average_lead_time': lambda: data['LeadTimeDays'].mean() if 'LeadTimeDays' in data.columns else 0,
                'median_lead_time': lambda: data['LeadTimeDays'].median() if 'LeadTimeDays' in data.columns else 0,
                'average_revenue': lambda: data['TotalAmount'].mean() if 'TotalAmount' in data.columns else 0,
                'revenue_by_channel': lambda: self._calculate_revenue_by_channel(data),
                'bookings_by_channel': lambda: self._calculate_bookings_by_channel(data),
                'conversion_rate': lambda: self._calculate_conversion_rate(data),
                'customer_acquisition_cost': lambda: self._calculate_cac(data),
                'return_on_marketing_investment': lambda: self._calculate_romi(data),
                'channel_performance_score': lambda: self._calculate_channel_performance_score(data),
                'marketing_efficiency_ratio': lambda: self._calculate_marketing_efficiency_ratio(data),
                'customer_segmentation_score': lambda: self._calculate_customer_segmentation_score(data),
                'booking_pattern_analysis': lambda: self._calculate_booking_pattern_analysis(data),
                'seasonal_marketing_effectiveness': lambda: self._calculate_seasonal_marketing_effectiveness(data),
                'competitive_positioning': lambda: self._calculate_competitive_positioning(data),
            }
            
            return calculations.get(kpi_name, lambda: 0)()
        except Exception as e:
            print(f"Erreur calcul KPI {kpi_name}: {e}")
            return 0
    
    def _calculate_revenue_by_channel(self, data: pd.DataFrame) -> Dict:
        """Calcule le revenu par canal"""
        try:
            if 'BookingChannelID' not in data.columns or 'TotalAmount' not in data.columns:
                return {}
            
            revenue_by_channel = data.groupby('BookingChannelID')['TotalAmount'].sum().to_dict()
            return revenue_by_channel
        except:
            return {}
    
    def _calculate_bookings_by_channel(self, data: pd.DataFrame) -> Dict:
        """Calcule le nombre de réservations par canal"""
        try:
            if 'BookingChannelID' not in data.columns:
                return {}
            
            bookings_by_channel = data.groupby('BookingChannelID').size().to_dict()
            return bookings_by_channel
        except:
            return {}
    
    def _calculate_conversion_rate(self, data: pd.DataFrame) -> float:
        """Calcule le taux de conversion (estimation)"""
        if 'BookingChannelID' not in data.columns:
            return 0
        
        # Estimation basée sur les canaux
        online_channels = [3, 4]  # ONLINE (BOOKING), ONLINE (EXPEDIA)
        online_bookings = data[data['BookingChannelID'].isin(online_channels)]
        
        if len(online_bookings) > 0:
            # Estimation: 5% de conversion pour les canaux online
            return 5.0
        else:
            # Estimation: 15% de conversion pour les canaux directs
            return 15.0
    
    def _calculate_cac(self, data: pd.DataFrame) -> float:
        """Calcule le coût d'acquisition client"""
        if 'BookingChannelID' not in data.columns or 'TotalAmount' not in data.columns:
            return 0
        
        # Estimation basée sur les canaux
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
    
    def _calculate_romi(self, data: pd.DataFrame) -> float:
        """Calcule le retour sur investissement marketing"""
        if 'TotalAmount' not in data.columns:
            return 0
        
        total_revenue = data['TotalAmount'].sum()
        cac = self._calculate_cac(data)
        total_bookings = len(data)
        
        if cac == 0:
            return 0
        
        # ROMI = (Revenu - Coût Marketing) / Coût Marketing
        marketing_cost = cac * total_bookings
        romi = ((total_revenue - marketing_cost) / marketing_cost) * 100 if marketing_cost > 0 else 0
        
        return romi
    
    def _calculate_channel_performance_score(self, data: pd.DataFrame) -> float:
        """Calcule le score de performance des canaux"""
        if 'BookingChannelID' not in data.columns or 'TotalAmount' not in data.columns:
            return 0
        
        try:
            channel_performance = data.groupby('BookingChannelID').agg({
                'TotalAmount': 'sum',
                'ReservationID': 'count',
                'IsCancelled': 'mean'
            }).reset_index()
            
            # Calculer le score composite
            channel_performance['AvgRevenue'] = channel_performance['TotalAmount'] / channel_performance['ReservationID']
            channel_performance['CancellationRate'] = channel_performance['IsCancelled'] * 100
            
            # Score basé sur revenu, volume et taux d'annulation
            total_revenue = channel_performance['TotalAmount'].sum()
            total_bookings = channel_performance['ReservationID'].sum()
            
            performance_scores = []
            for _, row in channel_performance.iterrows():
                revenue_score = (row['TotalAmount'] / total_revenue) * 40 if total_revenue > 0 else 0
                volume_score = (row['ReservationID'] / total_bookings) * 30 if total_bookings > 0 else 0
                cancellation_penalty = max(0, (20 - row['CancellationRate']) / 20 * 30)
                
                channel_score = revenue_score + volume_score + cancellation_penalty
                performance_scores.append(channel_score)
            
            return sum(performance_scores) / len(performance_scores) if performance_scores else 0
        except:
            return 0
    
    def _calculate_marketing_efficiency_ratio(self, data: pd.DataFrame) -> float:
        """Calcule le ratio d'efficacité marketing"""
        if 'TotalAmount' not in data.columns:
            return 0
        
        total_revenue = data['TotalAmount'].sum()
        cac = self._calculate_cac(data)
        total_bookings = len(data)
        
        if cac == 0:
            return 0
        
        # Efficacité = Revenu par euro investi en marketing
        marketing_investment = cac * total_bookings
        efficiency = total_revenue / marketing_investment if marketing_investment > 0 else 0
        
        return min(100, efficiency * 10)  # Normaliser sur 100
    
    def _calculate_customer_segmentation_score(self, data: pd.DataFrame) -> float:
        """Calcule le score de segmentation client"""
        if 'Nationality' not in data.columns:
            return 0
        
        # Diversité des nationalités
        unique_nationalities = data['Nationality'].nunique()
        total_customers = len(data)
        
        # Score basé sur la diversité et la distribution
        diversity_score = min(50, unique_nationalities * 2)
        
        # Distribution équilibrée
        nationality_counts = data['Nationality'].value_counts()
        if len(nationality_counts) > 0:
            max_share = nationality_counts.iloc[0] / total_customers
            balance_score = max(0, 50 - (max_share * 100))
        else:
            balance_score = 0
        
        return diversity_score + balance_score
    
    def _calculate_booking_pattern_analysis(self, data: pd.DataFrame) -> Dict:
        """Analyse les patterns de réservation"""
        if 'LeadTimeDays' not in data.columns:
            return {}
        
        try:
            lead_times = data['LeadTimeDays'].dropna()
            if len(lead_times) == 0:
                return {}
            
            # Catégoriser les patterns
            last_minute = len(lead_times[lead_times <= 7])  # ≤ 7 jours
            short_term = len(lead_times[(lead_times > 7) & (lead_times <= 30)])  # 8-30 jours
            medium_term = len(lead_times[(lead_times > 30) & (lead_times <= 90)])  # 31-90 jours
            long_term = len(lead_times[lead_times > 90])  # > 90 jours
            
            total_bookings = len(lead_times)
            
            return {
                'last_minute_rate': (last_minute / total_bookings) * 100,
                'short_term_rate': (short_term / total_bookings) * 100,
                'medium_term_rate': (medium_term / total_bookings) * 100,
                'long_term_rate': (long_term / total_bookings) * 100,
                'avg_lead_time': lead_times.mean(),
                'median_lead_time': lead_times.median()
            }
        except:
            return {}
    
    def _calculate_seasonal_marketing_effectiveness(self, data: pd.DataFrame) -> float:
        """Calcule l'efficacité marketing saisonnière"""
        if 'CheckInDate' not in data.columns or 'TotalAmount' not in data.columns:
            return 0
        
        try:
            # Analyser les revenus par mois
            monthly_revenue = data.groupby(data['CheckInDate'].dt.month)['TotalAmount'].sum()
            
            if len(monthly_revenue) < 2:
                return 0
            
            # Calculer la variance des revenus mensuels
            mean_revenue = monthly_revenue.mean()
            variance = monthly_revenue.var()
            
            # Coefficient de variation
            cv = (variance ** 0.5) / mean_revenue if mean_revenue > 0 else 0
            
            # Score d'efficacité (plus faible variance = plus efficace)
            effectiveness = max(0, 100 - (cv * 100))
            return min(100, effectiveness)
        except:
            return 0
    
    def _calculate_competitive_positioning(self, data: pd.DataFrame) -> float:
        """Calcule le positionnement concurrentiel"""
        if 'TotalAmount' not in data.columns or 'BookingChannelID' not in data.columns:
            return 0
        
        try:
            # Analyser la répartition des canaux
            channel_revenue = data.groupby('BookingChannelID')['TotalAmount'].sum()
            total_revenue = channel_revenue.sum()
            
            if total_revenue == 0:
                return 0
            
            # Score basé sur la diversification des canaux
            channel_shares = channel_revenue / total_revenue
            
            # Indice de Herfindahl (concentration)
            hhi = (channel_shares ** 2).sum()
            
            # Score de diversification (plus faible HHI = plus diversifié)
            diversification_score = max(0, 100 - (hhi * 100))
            
            return diversification_score
        except:
            return 0
    
    def describe_dashboard(self) -> Dict:
        data_analysis = self.analyze_data_patterns()
        
        return {
            "domain": "Marketing",
            "dashboard_components": [
                "📊 Cartes KPI: Revenu total, Nombre réservations, Taux annulation, Lead Time moyen",
                "📮 Réservations par canal (Barres + courbe %)",
                "💰 Revenu par canal (Barres horizontales)",
                "🌍 Revenu par nationalité (Treemap top 10)",
                "⏱️ ADR et Délai réservation par nationalité",
                "👥 Clients fidèles par canal (Diagramme anneau)",
                "🔥 Heatmap ADR (Variation prix mois/jour)",
                "📋 Tableau synthèse KPIs par canal"
            ],
            "current_data": data_analysis
        }
    
    def analyze_question(self, question: str) -> Dict:
        """Analyse dynamique basée sur les données réelles"""
        try:
            data_analysis = self.analyze_data_patterns()
            question_type = self.detect_question_type(question)
            
            # Analyse intelligente basée sur le type de question
            if question_type['comparison']:
                return self._analyze_comparison(question, data_analysis)
            elif question_type['trend']:
                return self._analyze_trends(question, data_analysis)
            elif question_type['optimization']:
                return self._analyze_optimization(question, data_analysis)
            elif any(word in question.lower() for word in ['canal', 'channel', 'booking', 'acquisition']):
                return self._analyze_channels_dynamic(question, data_analysis)
            elif any(word in question.lower() for word in ['annulation', 'annulé', 'taux']):
                return self._analyze_cancellations_dynamic(question, data_analysis)
            elif any(word in question.lower() for word in ['lead time', 'délai', 'réservation']):
                return self._analyze_lead_time_dynamic(question, data_analysis)
            elif any(word in question.lower() for word in ['client', 'fidélité', 'récurrent']):
                return self._analyze_customer_behavior_dynamic(question, data_analysis)
            elif any(word in question.lower() for word in ['revenu', 'chiffre', 'ca']):
                return self._analyze_revenue_dynamic(question, data_analysis)
            elif any(word in question.lower() for word in ['dashboard', 'tableau', 'vue']):
                return self._dashboard_overview(question, data_analysis)
            else:
                return self._general_marketing_analysis_dynamic(question, data_analysis)
                
        except Exception as e:
            return self.error_response(f"Erreur d'analyse marketing: {str(e)}")
    
    def _analyze_channels_dynamic(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse dynamique des canaux - VERSION CORRIGÉE"""
        try:
            # Vérification des données critiques
            if self.fact_reservation.empty:
                return self._fallback_channel_analysis(question, data_analysis)
            
            if 'TotalAmount' not in self.fact_reservation.columns:
                return self._fallback_channel_analysis(question, data_analysis)
            
            # Méthode robuste : analyser d'abord avec les IDs, puis essayer les noms
            channel_performance = self.fact_reservation.groupby('BookingChannelID').agg({
                'ReservationID': 'count',
                'TotalAmount': 'sum',
                'IsCancelled': 'mean'
            }).reset_index()
            
            channel_performance['AvgRevenue'] = channel_performance['TotalAmount'] / channel_performance['ReservationID']
            channel_performance['CancellationRate'] = channel_performance['IsCancelled'] * 100
            channel_performance = channel_performance.sort_values('TotalAmount', ascending=False)
            
            # Essayer d'obtenir les noms des canaux
            channel_mapping = {}
            if not self.dim_booking_channel.empty:
                try:
                    channel_mapping = dict(zip(self.dim_booking_channel['BookingChannelID'], self.dim_booking_channel['Booking Channel']))
                except:
                    # Si la colonne s'appelle différemment
                    channel_col = [col for col in self.dim_booking_channel.columns if 'channel' in col.lower() and col != 'BookingChannelID']
                    if channel_col:
                        channel_mapping = dict(zip(self.dim_booking_channel['BookingChannelID'], self.dim_booking_channel[channel_col[0]]))
            
            # Construire l'analyse détaillée
            channel_details = []
            total_revenue_all = channel_performance['TotalAmount'].sum()
            
            for _, row in channel_performance.head(10).iterrows():
                channel_id = row['BookingChannelID']
                channel_name = channel_mapping.get(channel_id, f"Canal {channel_id}")
                revenue_share = (row['TotalAmount'] / total_revenue_all * 100) if total_revenue_all > 0 else 0
                
                channel_details.append(
                    f"- **{channel_name}:** {row['ReservationID']:,.0f} réservations, "
                    f"{row['TotalAmount']:,.0f} € ({revenue_share:.1f}%), "
                    f"moyenne: {row['AvgRevenue']:,.0f} €, "
                    f"annulation: {row['CancellationRate']:.1f}%"
                )
            
            channel_summary = "\n".join(channel_details)
            
            # Identifier le top canal
            top_channel = channel_performance.iloc[0]
            top_channel_id = top_channel['BookingChannelID']
            top_channel_name = channel_mapping.get(top_channel_id, f"Canal {top_channel_id}")
            
            # Performance globale
            total_bookings = self.calculate_kpi_with_filters('bookings_count', question)
            total_revenue = self.calculate_kpi_with_filters('total_revenue', question)
            cancellation_rate = self.calculate_kpi_with_filters('cancellation_rate', question)
            avg_lead_time = self.calculate_kpi_with_filters('average_lead_time', question)
            
            response = f"""
📮 **Analyse des Canaux de Réservation**

🎯 **Canal le Plus Performant:**
- **{top_channel_name}** génère le plus de revenus
- Chiffre d'affaires: {top_channel['TotalAmount']:,.0f} €
- Réservations: {top_channel['ReservationID']:,.0f}
- Contribution: {(top_channel['TotalAmount'] / total_revenue.get('value', 1) * 100):.1f}% du revenu total

**📊 Performance Détail par Canal:**
{channel_summary}

**📈 Indicateurs Globaux:**
- Réservations totales: {total_bookings.get('value', 0):,}
- Revenu total: {total_revenue.get('value', 0):,.0f} €
- Taux d'annulation: {cancellation_rate.get('value', 0):.1f}%
- Lead Time moyen: {avg_lead_time.get('value', 0):.1f} jours

💡 **Recommandations Marketing:**
- Capitaliser sur {top_channel_name} (le plus rentable)
- Optimiser le mix canaux selon la rentabilité
- Améliorer conversion canaux sous-performants
- Personnaliser campagnes par canal
            """
            
            return {
                "type": "channel_analysis",
                "response": response.strip(),
                "data_used": self.get_available_columns(),
                "confidence": 0.9
            }
            
        except Exception as e:
            print(f"❌ Erreur analyse canaux: {e}")
            return self._fallback_channel_analysis(question, data_analysis)
    
    def _analyze_comparison(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse comparative entre différents éléments"""
        try:
            question_lower = question.lower()
            
            if any(word in question_lower for word in ['canal', 'channel']):
                # Comparaison des canaux
                return self._analyze_channel_comparison(question, data_analysis)
            elif any(word in question_lower for word in ['mois', 'trimestre', 'année']):
                # Comparaison temporelle
                return self._analyze_period_comparison(question, data_analysis)
            else:
                return self._general_comparison_analysis(question, data_analysis)
                
        except Exception as e:
            return self.error_response(f"Erreur analyse comparative: {str(e)}")
    
    def _analyze_channel_comparison(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse comparative des canaux"""
        channel_performance = self.fact_reservation.groupby('BookingChannelID').agg({
            'ReservationID': 'count',
            'TotalAmount': 'sum',
            'IsCancelled': 'mean'
        }).reset_index()
        
        channel_performance['AvgRevenue'] = channel_performance['TotalAmount'] / channel_performance['ReservationID']
        channel_performance['CancellationRate'] = channel_performance['IsCancelled'] * 100
        channel_performance = channel_performance.sort_values('TotalAmount', ascending=False)
        
        # Obtenir les noms des canaux
        channel_mapping = {}
        if not self.dim_booking_channel.empty:
            try:
                channel_mapping = dict(zip(self.dim_booking_channel['BookingChannelID'], self.dim_booking_channel['Booking Channel']))
            except:
                pass
        
        # Préparer la comparaison
        comparison_data = []
        for _, row in channel_performance.head(5).iterrows():
            channel_id = row['BookingChannelID']
            channel_name = channel_mapping.get(channel_id, f"Canal {channel_id}")
            comparison_data.append({
                'name': channel_name,
                'bookings': row['ReservationID'],
                'revenue': row['TotalAmount'],
                'avg_revenue': row['AvgRevenue'],
                'cancellation_rate': row['CancellationRate']
            })
        
        # Générer l'analyse comparative
        comparison_text = "\n".join([
            f"- **{channel['name']}:** {channel['revenue']:,.0f} € | {channel['bookings']} résas | "
            f"{channel['avg_revenue']:,.0f} €/résa | {channel['cancellation_rate']:.1f}% annul"
            for channel in comparison_data
        ])
        
        response = f"""
📊 **Analyse Comparative des Canaux**

**Comparaison des 5 Principaux Canaux:**
{comparison_text}

🔍 **Insights:**
- Meilleur canal par revenu: {comparison_data[0]['name']}
- Meilleur canal par volume: {max(comparison_data, key=lambda x: x['bookings'])['name']}
- Canal le plus rentable (moyenne): {max(comparison_data, key=lambda x: x['avg_revenue'])['name']}

💡 **Recommandations:**
- Allouer budget selon performance canal
- Améliorer canaux à fort potentiel
- Réduire dépendance canaux uniques
            """
        
        return {
            "type": "comparison_analysis",
            "response": response,
            "data_used": self.get_available_columns(),
            "confidence": 0.8
        }
    
    def _analyze_trends(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse des tendances temporelles"""
        try:
            if 'CheckInDate' not in self.fact_reservation.columns:
                return self.error_response("Données de dates non disponibles pour l'analyse des tendances")
            
            # Analyser les tendances mensuelles
            monthly_trends = self.fact_reservation.groupby(
                self.fact_reservation['CheckInDate'].dt.to_period('M')
            ).agg({
                'ReservationID': 'count',
                'TotalAmount': 'sum'
            }).tail(6)
            
            trends_analysis = []
            prev_revenue = None
            
            for period, row in monthly_trends.iterrows():
                current_revenue = row['TotalAmount']
                current_bookings = row['ReservationID']
                
                if prev_revenue is not None:
                    growth = ((current_revenue - prev_revenue) / prev_revenue * 100) if prev_revenue > 0 else 0
                    trend_icon = "📈" if growth > 5 else "📉" if growth < -5 else "➡️"
                    trends_analysis.append(f"- {period.strftime('%b %Y')}: {current_revenue:,.0f} € ({growth:+.1f}%) {trend_icon}")
                else:
                    trends_analysis.append(f"- {period.strftime('%b %Y')}: {current_revenue:,.0f} €")
                
                prev_revenue = current_revenue
            
            response = f"""
📈 **Analyse des Tendances Marketing**

**Évolution Mensuelle (6 derniers mois):**
{"\n".join(trends_analysis)}

🎯 **Tendances Identifiées:**
- {"Croissance positive" if any("📈" in trend for trend in trends_analysis) else "Stabilité relative"}
- Saisonnalité potentielle à analyser
- Performance canaux en évolution

💡 **Recommandations:**
- Capitaliser sur les mois performants
- Développer stratégie pour mois faibles
- Ajuster budget marketing selon tendances
            """
            
            return {
                "type": "trend_analysis",
                "response": response,
                "data_used": self.get_available_columns(),
                "confidence": 0.8
            }
            
        except Exception as e:
            return self.error_response(f"Erreur analyse tendances: {str(e)}")
    
    def _analyze_revenue_dynamic(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse détaillée des revenus"""
        total_revenue = self.calculate_kpi_with_filters('total_revenue', question)
        total_bookings = self.calculate_kpi_with_filters('bookings_count', question)
        avg_revenue = self.calculate_kpi_with_filters('average_revenue', question)
        cancellation_rate = self.calculate_kpi_with_filters('cancellation_rate', question)
        
        # Calcul du revenu perdu
        revenue_lost = total_revenue.get('value', 0) * (cancellation_rate.get('value', 0) / 100)
        
        response = f"""
💰 **Analyse des Revenus Marketing**

**Performance Financière:**
- Revenu Total: {total_revenue.get('value', 0):,.0f} €
- Volume Réservations: {total_bookings.get('value', 0):,}
- Panier Moyen: {avg_revenue.get('value', 0):,.0f} €
- Revenu Perdu (Annulations): {revenue_lost:,.0f} €

**📊 Efficacité Marketing:**
- Taux de Conversion: À calculer avec données visiteurs
- Coût d'Acquisition Client: À déterminer avec budget marketing
- Retour sur Investissement: Analyse à approfondir

💡 **Optimisation Revenus:**
- Augmenter le panier moyen via upselling
- Réduire le taux d'annulation
- Améliorer le taux de conversion
            """
        
        return {
            "type": "revenue_analysis",
            "response": response,
            "data_used": self.get_available_columns(),
            "confidence": 0.9
        }
    
    def _fallback_channel_analysis(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse de secours"""
        total_bookings = self.calculate_kpi_with_filters('bookings_count', question)
        total_revenue = self.calculate_kpi_with_filters('total_revenue', question)
        
        response = f"""
📮 **Analyse Marketing - Données Disponibles**

**Activité Commerciale:**
- Réservations totales: {total_bookings.get('value', 0):,}
- Revenu total: {total_revenue.get('value', 0):,.0f} €

📊 **Données Chargées:**
{self.get_data_summary()}

💡 **Pour des analyses avancées:**
- Vérifiez les colonnes dans Reservation-Facts.csv
- Assurez-vous que TotalAmount contient des valeurs
- Vérifiez la correspondance des BookingChannelID
            """
        
        return {
            "type": "fallback_analysis",
            "response": response,
            "data_used": self.get_available_columns(),
            "confidence": 0.6
        }

    # Garder les autres méthodes existantes (_analyze_cancellations_dynamic, etc.)
    def _analyze_cancellations_dynamic(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse dynamique des annulations"""
        cancellation_rate = self.calculate_kpi_with_filters('cancellation_rate', question)
        total_bookings = self.calculate_kpi_with_filters('total_bookings', question)
        total_revenue = self.calculate_kpi_with_filters('total_revenue', question)
        
        revenue_lost = total_revenue.get('value', 0) * (cancellation_rate.get('value', 0) / 100)
        cancelled_bookings = int((cancellation_rate.get('value', 0) / 100) * total_bookings.get('value', 0))
        
        response = f"""
❌ **Analyse des Annulations - Impact Marketing**

**Impact Commercial:**
- Taux d'Annulation: {cancellation_rate.get('value', 0):.1f}%
- Réservations Annulées: {cancelled_bookings:,} sur {total_bookings.get('value', 0):,} total
- Revenu Perdu (estimation): {revenue_lost:,.0f} €

📊 **Conséquences:**
- Perte de revenus directs
- Impact sur la planification capacité
- Coûts marketing non optimisés

💡 **Stratégies Correctives:**
- Analyser causes annulation par canal
- Optimiser communication pré-réservation
- Améliorer expérience booking
- Cibler campagnes de remarketing
        """
        
        return {
            "type": "cancellation_analysis",
            "response": response.strip(),
            "data_used": self.get_available_columns(),
            "confidence": 0.9
        }
    
    def _analyze_lead_time_dynamic(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse dynamique du lead time"""
        avg_lead_time = self.calculate_kpi_with_filters('average_lead_time', question)
        total_bookings = self.calculate_kpi_with_filters('total_bookings', question)
        
        response = f"""
⏱️ **Analyse du Délai de Réservation (Lead Time)**

**Lead Time Moyen:** {avg_lead_time.get('value', 0):.1f} jours
**Volume Réservations:** {total_bookings.get('value', 0):,}

🎯 **Implications Marketing:**
- Délai court → Réservations last-minute → Tarification dynamique
- Délai long → Planification campagnes → Marketing early-bird
- Mix optimal → Équilibre entre prévisibilité et flexibilité

💡 **Optimisation:**
- Adapter campagnes selon le délai de réservation
- Développer offres early-bird pour délais longs
- Cibler promotions last-minute pour délais courts
        """
        
        return {
            "type": "lead_time_analysis",
            "response": response.strip(),
            "data_used": self.get_available_columns(),
            "confidence": 0.8
        }
    
    def _analyze_customer_behavior_dynamic(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse dynamique du comportement client"""
        total_bookings = self.calculate_kpi_with_filters('total_bookings', question)
        avg_revenue = self.calculate_kpi_with_filters('average_revenue', question)
        
        response = f"""
👥 **Analyse du Comportement Client**

**Profil de Réservation:**
- Réservations totales: {total_bookings.get('value', 0):,}
- Dépense moyenne: {avg_revenue.get('value', 0):,.0f} €

📊 **Segmentation Client:**
- Clients fidèles vs nouveaux clients
- Préférences par canal de réservation
- Comportement de réservation (lead time, durée séjour)

💡 **Stratégies Marketing:**
- Développer programme de fidélisation
- Personnaliser communications par segment
- Optimiser expérience client omnicanale
        """
        
        return {
            "type": "customer_analysis",
            "response": response.strip(),
            "data_used": self.get_available_columns(),
            "confidence": 0.8
        }
    
    def _dashboard_overview(self, question: str, data_analysis: Dict) -> Dict:
        """Vue dashboard marketing"""
        dashboard = self.describe_dashboard()
        
        response = f"""
🎯 **Tableau de Bord Marketing - Vue d'Ensemble**

**📊 Performance Commerciale:**
- Réservations: {data_analysis.get('total_reservations', 0):,}
- Revenu: {data_analysis.get('total_revenue', 0):,.0f} €
- Taux annulation: {data_analysis.get('cancellation_rate', 0):.1f}%

**📈 Composants du Dashboard:**
""" + "\n".join([f"• {component}" for component in dashboard['dashboard_components']]) + """

**🔍 Domaines d'Analyse:**
- Performance canaux acquisition
- Comportement clients et fidélisation
- Optimisation campagnes marketing
- Analyse rentabilité par segment
        """
        
        return {
            "type": "dashboard_overview",
            "response": response,
            "data_used": self.get_available_columns(),
            "confidence": 0.9
        }
    
    def _general_marketing_analysis_dynamic(self, question: str, data_analysis: Dict) -> Dict:
        """Analyse marketing générale dynamique"""
        total_bookings = self.calculate_kpi_with_filters('bookings_count', question)
        total_revenue = self.calculate_kpi_with_filters('total_revenue', question)
        cancellation_rate = self.calculate_kpi_with_filters('cancellation_rate', question)
        avg_lead_time = self.calculate_kpi_with_filters('average_lead_time', question)
        
        response = f"""
🎯 **Analyse Marketing et Commerciale**

**📊 Performance Commerciale:**
- Réservations: {total_bookings.get('value', 0):,}
- Revenu: {total_revenue.get('value', 0):,.0f} €
- Taux d'annulation: {cancellation_rate.get('value', 0):.1f}%
- Lead Time moyen: {avg_lead_time.get('value', 0):.1f} jours

**🔍 Je peux analyser:**
- Performance par canal de réservation
- Taux de conversion et d'annulation
- Analyse des segments clients
- ROI des campagnes marketing
- Comportement des clients fidèles
- Tendances et évolutions temporelles
- Analyses comparatives détaillées

**💡 Posez-moi des questions complexes comme:**
- "Quel canal génère le plus de revenus et pourquoi?"
- "Comparez la performance des canaux directs vs online"
- "Analysez l'évolution des revenus sur les 6 derniers mois"
- "Quelle est la rentabilité par segment client?"
- "Comment optimiser notre mix marketing?"

**📈 Je base mes analyses sur vos données marketing réelles pour des insights actionnables!**
        """
        
        return {
            "type": "general_marketing",
            "response": response,
            "data_used": self.get_available_columns(),
            "confidence": 0.8
        }
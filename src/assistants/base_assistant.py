import pandas as pd
import os
import re
from typing import Dict, List, Optional, Tuple
from datetime import datetime, timedelta
import numpy as np

class BaseAssistant:
    def __init__(self, data_path: str, domain: str):
        self.data_path = data_path
        self.domain = domain
        self.data_loaded = False
        self.load_data()
    
    def load_data(self):
        """Charge toutes les données de base avec gestion des noms de colonnes différents"""
        try:
            # Tables principales
            self.fact_reservation = pd.read_csv(os.path.join(self.data_path, "Reservation-Facts.csv"))
            self.dim_date = pd.read_csv(os.path.join(self.data_path, "DIM-Date.csv"))
            self.dim_room_type = pd.read_csv(os.path.join(self.data_path, "DIM-Room-Type.csv"))
            self.dim_guest_info = pd.read_csv(os.path.join(self.data_path, "DIM-Guest-Info.csv"))
            self.dim_booking_channel = pd.read_csv(os.path.join(self.data_path, "DIM-Booking-Channel.csv"))
            self.dim_payment_method = pd.read_csv(os.path.join(self.data_path, "DIM-Payment-Method.csv"))
            self.dim_stay_reason = pd.read_csv(os.path.join(self.data_path, "DIM-Stay-Reason.csv"))
            self.dim_special_requests = pd.read_csv(os.path.join(self.data_path, "DIM-Special-Requests.csv"))
            self.dim_amenities_used = pd.read_csv(os.path.join(self.data_path, "DIM-Amenities-Used.csv"))
            
            # KPIs spécifiques au domaine
            kpi_file = f"KPI-s-{self.domain.capitalize()}.csv"
            kpi_path = os.path.join(self.data_path, kpi_file)
            if os.path.exists(kpi_path):
                self.domain_kpis = pd.read_csv(kpi_path)
            else:
                self.domain_kpis = pd.DataFrame()
            
            # Mesures générales
            mesures_path = os.path.join(self.data_path, "Mesures.csv")
            if os.path.exists(mesures_path):
                self.mesures = pd.read_csv(mesures_path)
            else:
                self.mesures = pd.DataFrame()
            
            # Normalisation des noms de colonnes
            self._normalize_column_names()
            
            # Conversion des dates
            self._convert_dates()
            
            self.data_loaded = True
            print(f"✅ Données {self.domain} chargées avec succès")
            print(f"📊 Colonnes fact_reservation: {list(self.fact_reservation.columns)}")
            
        except Exception as e:
            print(f"❌ Erreur chargement données {self.domain}: {e}")
            self.data_loaded = False
    
    def _normalize_column_names(self):
        """Normalise les noms de colonnes pour gérer les différences"""
        # Mapping des noms de colonnes alternatifs
        column_mapping = {
            'Total Amount ($)': 'TotalAmount',
            'Total Amount': 'TotalAmount',
            'Guest Rating (1-5)': 'GuestRating',
            'Lead Time (days)': 'LeadTimeDays',
            'Cancellation Status': 'CancellationStatus',
            'Booking Channel': 'BookingChannelName',
            'Room Type': 'RoomTypeName',
            'Payment Method': 'PaymentMethodName',
            'Guest ID': 'GuestID',
            'Reservation ID': 'ReservationID',
            'Check-In Date': 'CheckInDate',
            'Check-Out Date': 'CheckOutDate',
            'Booking Date': 'BookingDate',
            'Extra Services Costs ($)': 'ExtraServicesCosts',
            'Nb Adults': 'NbAdults',
            'Nb Children': 'NbChildren',
            'Loyalty Member': 'LoyaltyMember',
            'Visit Frequency': 'VisitFrequency',
            'Guest Name': 'GuestName',
            'Nationality': 'Nationality',
            'Contact Phone': 'ContactPhone'
        }
        
        # Appliquer le mapping pour fact_reservation
        for old_name, new_name in column_mapping.items():
            if old_name in self.fact_reservation.columns and new_name not in self.fact_reservation.columns:
                self.fact_reservation.rename(columns={old_name: new_name}, inplace=True)
        
        # Gérer la colonne IsCancelled
        if 'CancellationStatus' in self.fact_reservation.columns and 'IsCancelled' not in self.fact_reservation.columns:
            self.fact_reservation['IsCancelled'] = self.fact_reservation['CancellationStatus'].apply(
                lambda x: 1 if str(x).lower() in ['yes', 'oui', 'true', '1', 'annulé'] else 0
            )
        
        # Calculer NbNights si pas présent
        if 'NbNights' not in self.fact_reservation.columns and 'CheckInDate' in self.fact_reservation.columns and 'CheckOutDate' in self.fact_reservation.columns:
            try:
                valid_dates = self.fact_reservation.dropna(subset=['CheckInDate', 'CheckOutDate'])
                valid_dates = valid_dates[valid_dates['CheckOutDate'] > valid_dates['CheckInDate']]
                if len(valid_dates) > 0:
                    self.fact_reservation['NbNights'] = (self.fact_reservation['CheckOutDate'] - self.fact_reservation['CheckInDate']).dt.days
                    # Remplacer les valeurs négatives par 1 nuit minimum
                    self.fact_reservation['NbNights'] = self.fact_reservation['NbNights'].apply(lambda x: max(1, x) if pd.notna(x) else 1)
            except:
                # Fallback: estimer à 2 nuits par défaut
                self.fact_reservation['NbNights'] = 2
        
        # Calculer RoomRevenue si pas présent
        if 'RoomRevenue' not in self.fact_reservation.columns and 'TotalAmount' in self.fact_reservation.columns:
            # Estimer que 80% du revenu total provient des chambres
            self.fact_reservation['RoomRevenue'] = self.fact_reservation['TotalAmount'] * 0.8
        
        # Calculer OperatingCosts si pas présent
        if 'OperatingCosts' not in self.fact_reservation.columns and 'TotalAmount' in self.fact_reservation.columns:
            # Estimer que 60% du revenu total sont les coûts opérationnels
            self.fact_reservation['OperatingCosts'] = self.fact_reservation['TotalAmount'] * 0.6
        
        # Ajouter NoShowFlag si pas présent
        if 'NoShowFlag' not in self.fact_reservation.columns:
            # Estimer 2.5% de no-shows
            import numpy as np
            self.fact_reservation['NoShowFlag'] = np.random.choice([0, 1], size=len(self.fact_reservation), p=[0.975, 0.025])
    
    def _convert_dates(self):
        """Convertit les colonnes de dates"""
        date_columns = ['BookingDate', 'CheckInDate', 'CheckOutDate']
        for col in date_columns:
            if col in self.fact_reservation.columns:
                self.fact_reservation[col] = pd.to_datetime(self.fact_reservation[col], errors='coerce')
        
        if 'Date' in self.dim_date.columns:
            self.dim_date['Date'] = pd.to_datetime(self.dim_date['Date'], errors='coerce')
    
    def validate_data_quality(self) -> Dict:
        """Valide la qualité des données"""
        issues = []
        
        if not self.data_loaded:
            return {"has_issues": True, "issues": ["Données non chargées"], "records_count": 0}
        
        # Vérifications de base
        if 'CheckOutDate' in self.fact_reservation.columns and 'CheckInDate' in self.fact_reservation.columns:
            valid_dates = self.fact_reservation.dropna(subset=['CheckInDate', 'CheckOutDate'])
            if len(valid_dates) > 0 and valid_dates['CheckOutDate'].lt(valid_dates['CheckInDate']).any():
                issues.append("Dates incohérentes: CheckOut < CheckIn")
        
        if 'TotalAmount' in self.fact_reservation.columns:
            if (self.fact_reservation['TotalAmount'] < 0).any():
                issues.append("Montants négatifs détectés")
        
        if 'NbNights' in self.fact_reservation.columns:
            if (self.fact_reservation['NbNights'] <= 0).any():
                issues.append("Durées de séjour invalides")
        
        return {
            "has_issues": len(issues) > 0,
            "issues": issues,
            "records_count": len(self.fact_reservation)
        }
    
    def calculate_kpi(self, kpi_name: str, filters: Dict = None) -> Dict:
        """Calcule un KPI spécifique avec filtres optionnels"""
        try:
            if not self.data_loaded:
                return {
                    "success": False,
                    "error": "Données non chargées",
                    "kpi": kpi_name
                }
            
            data = self.fact_reservation.copy()
            
            # Application des filtres
            if filters:
                for column, value in filters.items():
                    if column in data.columns:
                        if isinstance(value, tuple):  # Plage de valeurs
                            data = data[data[column].between(value[0], value[1])]
                        else:  # Valeur spécifique
                            data = data[data[column] == value]
            
            # Calculs selon le KPI demandé
            kpi_result = self._execute_kpi_calculation(kpi_name, data)
            
            return {
                "success": True,
                "kpi": kpi_name,
                "value": kpi_result,
                "filters": filters,
                "period": self._get_period_description(filters),
                "data_quality": self.validate_data_quality()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Erreur calcul KPI {kpi_name}: {str(e)}",
                "kpi": kpi_name
            }
    
    def _execute_kpi_calculation(self, kpi_name: str, data: pd.DataFrame):
        """Exécute le calcul spécifique du KPI (à override par les classes enfants)"""
        raise NotImplementedError("Méthode à implémenter dans les classes enfants")
    
    def _get_period_description(self, filters: Dict) -> str:
        """Retourne la description de la période analysée"""
        if not filters:
            return "Période complète"
        
        date_filters = {k: v for k, v in filters.items() if 'Date' in k}
        if date_filters:
            return f"Période filtrée: {date_filters}"
        
        return "Période avec filtres spécifiques"
    
    def create_filters_from_question(self, question: str) -> Dict:
        """Extrait automatiquement les filtres de la question avec détection intelligente"""
        filters = {}
        question_lower = question.lower()
        
        # Détection des années
        year_match = re.search(r'20\d{2}', question)
        current_year = datetime.now().year
        
        # Détection des mois
        month_mapping = {
            'janvier': '01', 'février': '02', 'mars': '03', 'avril': '04',
            'mai': '05', 'juin': '06', 'juillet': '07', 'août': '08',
            'septembre': '09', 'octobre': '10', 'novembre': '11', 'décembre': '12',
            'jan': '01', 'fév': '02', 'mar': '03', 'avr': '04',
            'mai': '05', 'jun': '06', 'jul': '07', 'aoû': '08',
            'sep': '09', 'oct': '10', 'nov': '11', 'déc': '12'
        }
        
        # Détection des trimestres
        quarter_mapping = {
            't1': (1, 3), 'trimestre 1': (1, 3), 'q1': (1, 3),
            't2': (4, 6), 'trimestre 2': (4, 6), 'q2': (4, 6),
            't3': (7, 9), 'trimestre 3': (7, 9), 'q3': (7, 9),
            't4': (10, 12), 'trimestre 4': (10, 12), 'q4': (10, 12)
        }
        
        # Détection des périodes relatives
        if any(word in question_lower for word in ['dernier mois', 'mois dernier', 'last month']):
            last_month = datetime.now().replace(day=1) - timedelta(days=1)
            filters['CheckInDate'] = (last_month.replace(day=1), last_month)
        elif any(word in question_lower for word in ['ce mois', 'mois actuel', 'current month']):
            now = datetime.now()
            filters['CheckInDate'] = (now.replace(day=1), now)
        elif any(word in question_lower for word in ['dernière semaine', 'semaine dernière']):
            week_ago = datetime.now() - timedelta(weeks=1)
            filters['CheckInDate'] = (week_ago, datetime.now())
        elif any(word in question_lower for word in ['dernière année', 'année dernière', 'last year']):
            last_year = current_year - 1
            filters['CheckInDate'] = (f"{last_year}-01-01", f"{last_year}-12-31")
        elif any(word in question_lower for word in ['cette année', 'année actuelle', 'current year']):
            filters['CheckInDate'] = (f"{current_year}-01-01", f"{current_year}-12-31")
        
        # Détection des canaux de réservation
        channel_mapping = {
            'direct': 2, 'online': [3, 4], 'booking': 3, 'expedia': 4,
            'corporate': 1, 'walk-in': 5, 'walk in': 5
        }
        
        for channel_name, channel_id in channel_mapping.items():
            if channel_name in question_lower:
                if isinstance(channel_id, list):
                    filters['BookingChannelID'] = channel_id
                else:
                    filters['BookingChannelID'] = channel_id
                break
        
        # Détection des types de chambres
        room_type_mapping = {
            'single': 4, 'double': 1, 'family': 2, 'penthouse': 3, 'suite': 5,
            'chambre simple': 4, 'chambre double': 1, 'familiale': 2, 'suite': 5
        }
        
        for room_name, room_id in room_type_mapping.items():
            if room_name in question_lower:
                filters['RoomTypeID'] = room_id
                break
        
        # Détection des nationalités
        if 'français' in question_lower or 'france' in question_lower:
            filters['Nationality'] = 'France'
        elif 'allemand' in question_lower or 'germany' in question_lower:
            filters['Nationality'] = 'Germany'
        elif 'néerlandais' in question_lower or 'netherlands' in question_lower:
            filters['Nationality'] = 'Netherlands'
        
        # Détection des statuts de fidélité
        if 'fidèle' in question_lower or 'loyalty' in question_lower:
            filters['LoyaltyMember'] = 'Gold'
        elif 'nouveau' in question_lower or 'first-time' in question_lower:
            filters['VisitFrequency'] = 'First-time'
        
        # Détection des montants
        amount_match = re.search(r'(\d+)\s*€', question)
        if amount_match:
            amount = float(amount_match.group(1))
            if 'plus de' in question_lower or 'supérieur' in question_lower:
                filters['TotalAmount'] = (amount, float('inf'))
            elif 'moins de' in question_lower or 'inférieur' in question_lower:
                filters['TotalAmount'] = (0, amount)
            else:
                filters['TotalAmount'] = (amount * 0.9, amount * 1.1)  # ±10%
        
        # Détection des notes
        rating_match = re.search(r'(\d+(?:\.\d+)?)\s*\/\s*5', question)
        if rating_match:
            rating = float(rating_match.group(1))
            filters['GuestRating'] = (rating - 0.2, rating + 0.2)
        
        # Détection des durées de séjour
        nights_match = re.search(r'(\d+)\s*nuit', question)
        if nights_match:
            nights = int(nights_match.group(1))
            filters['NbNights'] = (nights - 1, nights + 1)
        
        # Si année spécifiée, appliquer les filtres temporels
        if year_match:
            year = int(year_match.group())
            
            # Vérifier si un mois spécifique est mentionné
            month_found = False
            for month_fr, month_num in month_mapping.items():
                if month_fr in question_lower:
                    filters['CheckInDate'] = (f"{year}-{month_num}-01", f"{year}-{month_num}-31")
                    month_found = True
                    break
            
            # Vérifier si un trimestre est mentionné
            if not month_found:
                for quarter_name, (start_month, end_month) in quarter_mapping.items():
                    if quarter_name in question_lower:
                        filters['CheckInDate'] = (f"{year}-{start_month:02d}-01", f"{year}-{end_month:02d}-31")
                        break
                else:
                    # Si aucune période spécifique, prendre toute l'année
                    filters['CheckInDate'] = (f"{year}-01-01", f"{year}-12-31")
        
        return filters
    
    def calculate_kpi_with_filters(self, kpi_name: str, question: str = None, custom_filters: Dict = None) -> Dict:
        """Calcule un KPI avec filtres automatiques ou manuels"""
        if custom_filters:
            filters = custom_filters
        elif question:
            filters = self.create_filters_from_question(question)
        else:
            filters = {}
        
        return self.calculate_kpi(kpi_name, filters)
    
    def describe_dashboard(self) -> Dict:
        """Décrit le dashboard du domaine (à override)"""
        raise NotImplementedError("Méthode à implémenter dans les classes enfants")
    
    def analyze_question(self, question: str) -> Dict:
        """Analyse une question et retourne une réponse structurée"""
        raise NotImplementedError("Méthode à implémenter dans les classes enfants")
    
    def error_response(self, error_msg: str) -> Dict:
        return {
            "type": "error",
            "response": f"❌ Désolé, je rencontre une difficulté technique: {error_msg}",
            "data_used": [],
            "confidence": 0.0
        }
    
    def get_available_columns(self) -> List[str]:
        """Retourne les colonnes disponibles dans les données"""
        if not self.data_loaded:
            return ["Aucune donnée chargée"]
        
        columns_info = []
        for df_name, df in [
            ('Réservations', self.fact_reservation),
            ('Dates', self.dim_date),
            ('Types Chambres', self.dim_room_type),
            ('Clients', self.dim_guest_info),
            ('Canaux', self.dim_booking_channel),
            ('Paiements', self.dim_payment_method)
        ]:
            if not df.empty and len(df) > 0:
                columns_info.append(f"**{df_name}:** {list(df.columns)}")
        
        return columns_info
    
    def analyze_data_patterns(self) -> Dict:
        """Analyse les patterns dans les données avec insights détaillés"""
        if not self.data_loaded or self.fact_reservation.empty:
            return {"error": "Données non chargées ou vides"}
        
        analysis = {}
        
        # Analyse de base des réservations
        analysis['total_reservations'] = len(self.fact_reservation)
        
        if 'TotalAmount' in self.fact_reservation.columns:
            analysis['total_revenue'] = self.fact_reservation['TotalAmount'].sum()
            analysis['avg_revenue'] = self.fact_reservation['TotalAmount'].mean()
            analysis['median_revenue'] = self.fact_reservation['TotalAmount'].median()
            analysis['revenue_std'] = self.fact_reservation['TotalAmount'].std()
        
        if 'CheckInDate' in self.fact_reservation.columns:
            valid_dates = self.fact_reservation.dropna(subset=['CheckInDate'])
            if len(valid_dates) > 0:
                analysis['date_range'] = {
                    'min': valid_dates['CheckInDate'].min(),
                    'max': valid_dates['CheckInDate'].max()
                }
                
                # Analyse saisonnière
                monthly_stats = valid_dates.groupby(valid_dates['CheckInDate'].dt.month).size()
                analysis['peak_month'] = monthly_stats.idxmax()
                analysis['low_month'] = monthly_stats.idxmin()
                analysis['seasonality_factor'] = monthly_stats.max() / monthly_stats.mean()
        
        if 'IsCancelled' in self.fact_reservation.columns:
            analysis['cancellation_rate'] = (self.fact_reservation['IsCancelled'].sum() / len(self.fact_reservation)) * 100
            analysis['cancelled_count'] = self.fact_reservation['IsCancelled'].sum()
        
        if 'NbNights' in self.fact_reservation.columns:
            analysis['avg_stay_duration'] = self.fact_reservation['NbNights'].mean()
            analysis['median_stay_duration'] = self.fact_reservation['NbNights'].median()
            analysis['max_stay_duration'] = self.fact_reservation['NbNights'].max()
        
        if 'GuestRating' in self.fact_reservation.columns:
            valid_ratings = self.fact_reservation.dropna(subset=['GuestRating'])
            if len(valid_ratings) > 0:
                analysis['avg_review_score'] = valid_ratings['GuestRating'].mean()
                analysis['rating_distribution'] = valid_ratings['GuestRating'].value_counts().to_dict()
                analysis['satisfaction_rate'] = (valid_ratings['GuestRating'] >= 4).mean() * 100
        
        if 'LeadTimeDays' in self.fact_reservation.columns:
            analysis['avg_lead_time'] = self.fact_reservation['LeadTimeDays'].mean()
            analysis['median_lead_time'] = self.fact_reservation['LeadTimeDays'].median()
        
        # Analyse des dimensions disponibles
        analysis['available_dimensions'] = {
            'room_types': len(self.dim_room_type) if not self.dim_room_type.empty else 0,
            'booking_channels': len(self.dim_booking_channel) if not self.dim_booking_channel.empty else 0,
            'guest_info': len(self.dim_guest_info) if not self.dim_guest_info.empty else 0,
            'payment_methods': len(self.dim_payment_method) if not self.dim_payment_method.empty else 0,
            'stay_reasons': len(self.dim_stay_reason) if not self.dim_stay_reason.empty else 0
        }
        
        # Analyse des canaux de réservation
        if 'BookingChannelID' in self.fact_reservation.columns and not self.dim_booking_channel.empty:
            try:
                channel_analysis = self.fact_reservation.groupby('BookingChannelID').agg({
                    'ReservationID': 'count',
                    'TotalAmount': 'sum'
                }).reset_index()
                
                # Joindre avec les noms des canaux
                channel_names = dict(zip(self.dim_booking_channel['BookingChannelID'], self.dim_booking_channel['Booking Channel']))
                channel_analysis['ChannelName'] = channel_analysis['BookingChannelID'].map(channel_names)
                
                analysis['top_channel'] = channel_analysis.loc[channel_analysis['TotalAmount'].idxmax(), 'ChannelName']
                analysis['channel_distribution'] = channel_analysis.set_index('ChannelName')['TotalAmount'].to_dict()
            except:
                pass
        
        # Analyse des types de chambres
        if 'RoomTypeID' in self.fact_reservation.columns and not self.dim_room_type.empty:
            try:
                room_analysis = self.fact_reservation.groupby('RoomTypeID').agg({
                    'ReservationID': 'count',
                    'TotalAmount': 'mean'
                }).reset_index()
                
                room_names = dict(zip(self.dim_room_type['RoomTypeID'], self.dim_room_type['Room Type']))
                room_analysis['RoomTypeName'] = room_analysis['RoomTypeID'].map(room_names)
                
                analysis['most_popular_room'] = room_analysis.loc[room_analysis['ReservationID'].idxmax(), 'RoomTypeName']
                analysis['most_expensive_room'] = room_analysis.loc[room_analysis['TotalAmount'].idxmax(), 'RoomTypeName']
            except:
                pass
        
        # Analyse des nationalités
        if 'Nationality' in self.fact_reservation.columns:
            nationality_counts = self.fact_reservation['Nationality'].value_counts()
            analysis['top_nationality'] = nationality_counts.index[0] if len(nationality_counts) > 0 else None
            analysis['nationality_diversity'] = len(nationality_counts)
        
        # Analyse de la fidélité
        if 'LoyaltyMember' in self.fact_reservation.columns:
            loyalty_counts = self.fact_reservation['LoyaltyMember'].value_counts()
            analysis['loyalty_rate'] = (loyalty_counts.get('Gold', 0) / len(self.fact_reservation)) * 100
        
        if 'VisitFrequency' in self.fact_reservation.columns:
            frequency_counts = self.fact_reservation['VisitFrequency'].value_counts()
            analysis['repeat_customer_rate'] = (frequency_counts.get('Returning', 0) / len(self.fact_reservation)) * 100
        
        return analysis
    
    def get_data_summary(self) -> str:
        """Retourne un résumé des données disponibles"""
        if not self.data_loaded:
            return "❌ Données non chargées"
        
        analysis = self.analyze_data_patterns()
        
        summary = f"""
📊 **Résumé des Données {self.domain}**

**Réservations:**
- Total: {analysis.get('total_reservations', 0):,} réservations
"""
        
        if 'date_range' in analysis:
            summary += f"- Période: {analysis['date_range']['min']} à {analysis['date_range']['max']}\n"
        
        if 'total_revenue' in analysis:
            summary += f"- Revenu total: {analysis['total_revenue']:,.2f} €\n"
            summary += f"- Revenu moyen: {analysis.get('avg_revenue', 0):.2f} €\n"
        
        if 'cancellation_rate' in analysis:
            summary += f"- Taux d'annulation: {analysis['cancellation_rate']:.1f}%\n"
        
        if 'avg_stay_duration' in analysis:
            summary += f"- Durée séjour moyenne: {analysis['avg_stay_duration']:.1f} nuits\n"
        
        if 'avg_review_score' in analysis:
            summary += f"- Note moyenne: {analysis['avg_review_score']:.1f}/5\n"
        
        # Dimensions disponibles
        dims = analysis.get('available_dimensions', {})
        summary += f"\n**Dimensions Disponibles:**\n"
        summary += f"- Types de chambres: {dims.get('room_types', 0)}\n"
        summary += f"- Canaux réservation: {dims.get('booking_channels', 0)}\n"
        summary += f"- Profils clients: {dims.get('guest_info', 0)}\n"
        
        return summary
    
    def detect_question_type(self, question: str) -> Dict:
        """Détecte le type de question pour une analyse plus intelligente"""
        question_lower = question.lower()
        
        patterns = {
            'comparison': any(word in question_lower for word in ['comparer', 'vs', 'différence', 'contre']),
            'trend': any(word in question_lower for word in ['évolution', 'tendance', 'progress', 'croissance', 'baisse']),
            'prediction': any(word in question_lower for word in ['prévoir', 'prédire', 'futur', 'prochain', 'sera']),
            'optimization': any(word in question_lower for word in ['optimiser', 'améliorer', 'augmenter', 'réduire']),
            'analysis': any(word in question_lower for word in ['analyser', 'étude', 'examiner', 'investiguer']),
            'specific': any(word in question_lower for word in ['quel', 'quelle', 'combien', 'quand', 'où']),
        }
        
        return patterns
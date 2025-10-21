import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from datetime import datetime
import json
from typing import Dict, List

class EmailService:
    def __init__(self):
        self.smtp_user = os.getenv('EMAIL_USER', 'ourbatima@gmail.com')
        self.smtp_password = os.getenv('EMAIL_PASSWORD', 'gqdnnwgsfyicgepz')
        self.smtp_server = 'smtp.gmail.com'
        self.smtp_port = 587
    
    def send_dashboard_email(self, recipient_email: str, subject: str, message: str, 
                           domain: str, options: Dict) -> Dict:
        """Envoie un email avec le dashboard et les analyses"""
        try:
            # Créer le message
            msg = MIMEMultipart('related')
            msg['From'] = f'Hotel AI System <{self.smtp_user}>'
            msg['To'] = recipient_email
            msg['Subject'] = subject
            
            # Générer le contenu HTML
            html_content = self._generate_email_content(domain, message, options)
            msg.attach(MIMEText(html_content, 'html'))
            
            # Connexion et envoi
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.smtp_user, self.smtp_password)
            server.send_message(msg)
            server.quit()
            
            return {"success": True, "message": "Email envoyé avec succès"}
            
        except Exception as e:
            return {"success": False, "error": f"Erreur envoi email: {str(e)}"}
    
    def _generate_email_content(self, domain: str, custom_message: str, options: Dict) -> str:
        """Génère le contenu HTML de l'email"""
        
        domain_info = {
            'finance': {'name': 'Finance', 'icon': '💰', 'color': '#28a745'},
            'marketing': {'name': 'Marketing', 'icon': '📈', 'color': '#007bff'},
            'operations': {'name': 'Opérations', 'icon': '⚙️', 'color': '#fd7e14'},
            'relations_client': {'name': 'Relations Client', 'icon': '👥', 'color': '#e83e8c'},
            'direction': {'name': 'Direction', 'icon': '🎯', 'color': '#6c757d'}
        }
        
        domain_data = domain_info.get(domain, domain_info['finance'])
        current_date = datetime.now().strftime('%d/%m/%Y %H:%M')
        
        # Générer les sections basées sur les options
        sections_html = ""
        
        if options.get('include_dashboard', True):
            sections_html += self._generate_dashboard_section(domain, domain_data)
        
        if options.get('include_kpis', True):
            sections_html += self._generate_kpis_section(domain, domain_data)
        
        if options.get('include_analysis', True):
            sections_html += self._generate_analysis_section(domain, domain_data)
        
        if options.get('include_recommendations', True):
            sections_html += self._generate_recommendations_section(domain, domain_data)
        
        html_template = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>{domain_data['name']} Dashboard</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background-color: #f5f5f5;
            margin: 0;
            padding: 0;
        }}
        .container {{
            max-width: 800px;
            margin: 20px auto;
            background-color: white;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        }}
        .header {{
            background: linear-gradient(135deg, {domain_data['color']} 0%, #764ba2 100%);
            color: white;
            padding: 40px 30px;
            text-align: center;
        }}
        .header h1 {{
            margin: 0;
            font-size: 32px;
            font-weight: 700;
        }}
        .header .subtitle {{
            font-size: 16px;
            opacity: 0.9;
            margin-top: 10px;
        }}
        .content {{
            padding: 40px 30px;
            background-color: white;
        }}
        .section {{
            margin-bottom: 40px;
            padding: 25px;
            background: #f8fafc;
            border-radius: 10px;
            border-left: 4px solid {domain_data['color']};
        }}
        .section h2 {{
            color: {domain_data['color']};
            margin-top: 0;
            font-size: 20px;
            display: flex;
            align-items: center;
            gap: 10px;
        }}
        .kpi-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin-top: 20px;
        }}
        .kpi-card {{
            background: white;
            padding: 20px;
            border-radius: 8px;
            text-align: center;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }}
        .kpi-value {{
            font-size: 24px;
            font-weight: bold;
            color: {domain_data['color']};
            margin: 10px 0;
        }}
        .kpi-label {{
            font-size: 14px;
            color: #666;
        }}
        .analysis-item {{
            background: white;
            padding: 15px;
            margin: 10px 0;
            border-radius: 6px;
            border-left: 3px solid {domain_data['color']};
        }}
        .recommendation {{
            background: white;
            padding: 15px;
            margin: 10px 0;
            border-radius: 6px;
            border: 1px solid #e1e8ed;
        }}
        .footer {{
            padding: 25px;
            text-align: center;
            font-size: 14px;
            color: #666;
            background-color: #f9f9f9;
            border-top: 1px solid #e0e0e0;
        }}
        .custom-message {{
            background: #e3f2fd;
            padding: 20px;
            border-radius: 8px;
            margin: 25px 0;
            border-left: 4px solid #2196f3;
        }}
        .dashboard-link {{
            display: inline-block;
            background: {domain_data['color']};
            color: white;
            padding: 12px 25px;
            text-decoration: none;
            border-radius: 6px;
            margin: 20px 0;
            font-weight: bold;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{domain_data['icon']} Dashboard {domain_data['name']}</h1>
            <div class="subtitle">Rapport Analytique Complet • Généré le {current_date}</div>
        </div>
        
        <div class="content">
            {f'<div class="custom-message"><strong>Message personnalisé:</strong><br>{custom_message}</div>' if custom_message else ''}
            
            {sections_html}
            
            <div style="text-align: center; margin-top: 30px;">
                <a href="https://votre-app.com/dashboard" class="dashboard-link">
                    📊 Accéder au Dashboard Complet
                </a>
            </div>
        </div>
        
        <div class="footer">
            <p>© {datetime.now().year} Hotel AI System. Tous droits réservés.</p>
            <p>Cet email a été généré automatiquement par le système d'intelligence artificielle.</p>
        </div>
    </div>
</body>
</html>
        """
        
        return html_template
    
    def _generate_dashboard_section(self, domain: str, domain_data: Dict) -> str:
        """Génère la section dashboard"""
        return f"""
        <div class="section">
            <h2>📊 Dashboard {domain_data['name']}</h2>
            <p>Vue d'ensemble complète des performances avec indicateurs en temps réel.</p>
            <div style="text-align: center; margin: 20px 0;">
                <div style="background: #f8f9fa; padding: 30px; border-radius: 8px; border: 2px dashed #dee2e6;">
                    <p style="margin: 0; color: #6c757d;">
                        <strong>Dashboard Power BI {domain_data['name']}</strong><br>
                        <small>Le dashboard interactif est disponible sur la plateforme</small>
                    </p>
                </div>
            </div>
        </div>
        """
    
    def _generate_kpis_section(self, domain: str, domain_data: Dict) -> str:
        """Génère la section KPIs"""
        # KPIs par domaine (exemples)
        kpis_data = {
            'finance': [
                {'label': 'Revenu Total', 'value': '245,680 €', 'trend': '+12%'},
                {'label': 'RevPAR', 'value': '156 €', 'trend': '+8%'},
                {'label': 'Taux Occupation', 'value': '78%', 'trend': '+5%'},
                {'label': 'Marge Nette', 'value': '42%', 'trend': '+3%'}
            ],
            'marketing': [
                {'label': 'Taux Conversion', 'value': '24%', 'trend': '+4%'},
                {'label': 'CAC', 'value': '45 €', 'trend': '-8%'},
                {'label': 'ROI Marketing', 'value': '320%', 'trend': '+15%'},
                {'label': 'Leads Générés', 'value': '1,245', 'trend': '+22%'}
            ],
            'operations': [
                {'label': 'Taux Occupation', 'value': '82%', 'trend': '+6%'},
                {'label': 'Durée Séjour Moy', 'value': '3.2 j', 'trend': '+0.4'},
                {'label': 'Taux Rotation', 'value': '68%', 'trend': '+8%'},
                {'label': 'Coût par Chambre', 'value': '28 €', 'trend': '-5%'}
            ],
            'relations_client': [
                {'label': 'NPS', 'value': '68', 'trend': '+12'},
                {'label': 'Satisfaction', 'value': '4.7/5', 'trend': '+0.3'},
                {'label': 'Taux Fidélité', 'value': '42%', 'trend': '+8%'},
                {'label': 'Taux Résolution', 'value': '94%', 'trend': '+6%'}
            ],
            'direction': [
                {'label': 'Croissance Revenue', 'value': '+18%', 'trend': '+4%'},
                {'label': 'Performance Globale', 'value': '86/100', 'trend': '+7'},
                {'label': 'Part de Marché', 'value': '24%', 'trend': '+3%'},
                {'label': 'Efficacité OPEX', 'value': '58%', 'trend': '+5%'}
            ]
        }
        
        kpis = kpis_data.get(domain, kpis_data['finance'])
        kpis_html = "".join([f"""
            <div class="kpi-card">
                <div class="kpi-value">{kpi['value']}</div>
                <div class="kpi-label">{kpi['label']}</div>
                <small style="color: {'#28a745' if '+' in kpi['trend'] else '#dc3545'}">
                    {kpi['trend']} vs période précédente
                </small>
            </div>
        """ for kpi in kpis])
        
        return f"""
        <div class="section">
            <h2>📈 Indicateurs Clés de Performance</h2>
            <p>Principaux métriques et tendances pour le domaine {domain_data['name']}.</p>
            <div class="kpi-grid">
                {kpis_html}
            </div>
        </div>
        """
    
    def _generate_analysis_section(self, domain: str, domain_data: Dict) -> str:
        """Génère la section analyse"""
        analyses = {
            'finance': [
                "Croissance revenue soutenue à +12% sur le trimestre",
                "Amélioration notable de la marge nette grâce à l'optimisation des coûts",
                "Performance RevPAR en hausse constante depuis 6 mois"
            ],
            'marketing': [
                "Campagnes digitales performantes avec un ROI de 320%",
                "Augmentation significative des conversions sur les canaux directs",
                "Réduction du coût d'acquisition client de 8%"
            ],
            'operations': [
                "Taux d'occupation record à 82% ce mois-ci",
                "Amélioration de l'efficacité opérationnelle avec réduction des coûts",
                "Optimisation des rotations de chambres réussie"
            ],
            'relations_client': [
                "NPS en forte progression à 68 points",
                "Satisfaction client à son plus haut niveau historique",
                "Programme de fidélisation générant 42% de clients récurrents"
            ],
            'direction': [
                "Performance globale excellente à 86/100",
                "Croissance solide et diversification des revenus",
                "Positionnement marché renforcé avec 24% de part"
            ]
        }
        
        analysis_items = analyses.get(domain, analyses['finance'])
        analysis_html = "".join([f'<div class="analysis-item">• {item}</div>' for item in analysis_items])
        
        return f"""
        <div class="section">
            <h2>🔍 Analyse Détailée</h2>
            <p>Points clés et insights pour le domaine {domain_data['name']}.</p>
            {analysis_html}
        </div>
        """
    
    def _generate_recommendations_section(self, domain: str, domain_data: Dict) -> str:
        """Génère la section recommandations"""
        recommendations = {
            'finance': [
                "Maintenir la stratégie tarifaire dynamique pour optimiser le RevPAR",
                "Diversifier les sources de revenus avec les services additionnels",
                "Renforcer le contrôle des coûts opérationnels"
            ],
            'marketing': [
                "Augmenter le budget des campagnes performantes",
                "Développer le marketing de contenu pour renforcer la notoriété",
                "Optimiser l'expérience de réservation mobile"
            ],
            'operations': [
                "Planifier les maintenances pendant les périodes creuses",
                "Automatiser les processus de check-in/check-out",
                "Renforcer la formation du personnel de service"
            ],
            'relations_client': [
                "Étendre le programme de fidélisation avec de nouveaux avantages",
                "Améliorer le suivi post-séjour pour augmenter la rétention",
                "Développer les enquêtes de satisfaction ciblées"
            ],
            'direction': [
                "Poursuivre la stratégie de croissance multi-canal",
                "Investir dans l'innovation technologique pour 2024",
                "Renforcer la marque employeur pour attirer les talents"
            ]
        }
        
        recos = recommendations.get(domain, recommendations['finance'])
        recos_html = "".join([f'<div class="recommendation">💡 {reco}</div>' for reco in recos])
        
        return f"""
        <div class="section">
            <h2>🎯 Recommandations Stratégiques</h2>
            <p>Actions prioritaires pour optimiser la performance.</p>
            {recos_html}
        </div>
        """
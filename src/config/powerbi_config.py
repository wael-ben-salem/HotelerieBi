#!/usr/bin/env python3
"""
Configuration des URLs Power BI pour l'intégration
"""

# URLs Power BI pour chaque domaine
POWERBI_CONFIG = {
    "finance": {
        "url": "https://app.powerbi.com/reportEmbed?reportId=c36ccaaf-fa4c-4ffb-8b66-804883992627&autoAuth=true&ctid=604f1a96-cbe8-43f8-abbf-f8eaf5d85730&actionBarEnabled=true&reportCopilotInEmbed=true",
        "description": "Dashboard Finance - KPIs financiers et revenus"
    },
    "marketing": {
        "url": "https://app.powerbi.com/reportEmbed?reportId=274989ee-83dc-4e7e-9ac0-0fb78bcc2b3c&autoAuth=true&ctid=604f1a96-cbe8-43f8-abbf-f8eaf5d85730",
        "description": "Dashboard Marketing - Canaux et acquisition client"
    },
    "operations": {
        "url": "https://app.powerbi.com/reportEmbed?reportId=5e045f5c-535e-4430-9de4-242a5e268ed1&autoAuth=true&ctid=604f1a96-cbe8-43f8-abbf-f8eaf5d85730",
        "description": "Dashboard Opérations - Gestion des chambres et équipements"
    },
    "relations_client": {
        "url": "https://app.powerbi.com/reportEmbed?reportId=a02fa0a4-c7b2-4182-b220-a77060b29f6f&autoAuth=true&ctid=604f1a96-cbe8-43f8-abbf-f8eaf5d85730",
        "description": "Dashboard Relations Client - Satisfaction et fidélisation"
    },
    "direction": {
        "url": "https://app.powerbi.com/reportEmbed?reportId=3c812db6-92a0-4821-ba13-70e9715b65fd&autoAuth=true&ctid=604f1a96-cbe8-43f8-abbf-f8eaf5d85730",
        "description": "Dashboard Direction - KPIs globaux et stratégie"
    }
}

def get_powerbi_url(domain):
    """Retourne l'URL Power BI pour un domaine donné"""
    return POWERBI_CONFIG.get(domain, {}).get("url")

def get_powerbi_description(domain):
    """Retourne la description du dashboard Power BI pour un domaine donné"""
    return POWERBI_CONFIG.get(domain, {}).get("description", "Dashboard non configuré")

def list_configured_dashboards():
    """Liste tous les dashboards Power BI configurés"""
    configured = []
    for domain, config in POWERBI_CONFIG.items():
        if config["url"]:
            configured.append({
                "domain": domain,
                "url": config["url"],
                "description": config["description"]
            })
    return configured

if __name__ == "__main__":
    print("📊 Configuration Power BI")
    print("=" * 30)
    
    configured = list_configured_dashboards()
    print(f"✅ {len(configured)} dashboard(s) Power BI configuré(s):")
    
    for dashboard in configured:
        print(f"\n🎯 {dashboard['domain'].capitalize()}:")
        print(f"   Description: {dashboard['description']}")
        print(f"   URL: {dashboard['url']}")
    
    print(f"\n📝 Pour ajouter d'autres dashboards:")
    print("1. Obtenez l'URL d'embed de votre rapport Power BI")
    print("2. Ajoutez-la dans POWERBI_CONFIG")
    print("3. Redémarrez l'application Streamlit")
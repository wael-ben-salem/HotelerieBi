let currentSession = null;
let currentDomain = 'finance';
let chatHistory = {};
let userData = null;
let accessibleDomains = [];
let domainNames = {};

// Navigation entre pages
function showPage(pageName) {
    document.querySelectorAll('.page').forEach(page => {
        page.classList.remove('active');
    });
    document.getElementById(`${pageName}-page`).classList.add('active');
    
    if (pageName === 'dashboard' && currentSession) {
        loadDashboard();
    }
}

// Popups
function showPresentation() {
    document.getElementById('presentation-popup').classList.add('active');
}

function openAIAssistant() {
    document.getElementById('ai-popup').classList.add('active');
    updateAIAssistantHeader();
    loadChatHistory();
}

function closePopup(popupId) {
    document.getElementById(popupId).classList.remove('active');
}

// Fonctions pour la présentation PDF
function openPresentationPDF() {
    window.open('/presentation', '_blank');
}

function downloadPresentation() {
    const link = document.createElement('a');
    link.href = '/presentation';
    link.download = 'Presentation_Hotel_AI_System.pdf';
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
}

// Login
document.getElementById('login-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const formData = new FormData(this);
    const loginData = {
        username: formData.get('username'),
        password: formData.get('password')
    };
    
    try {
        const response = await fetch('/api/login', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(loginData)
        });
        
        const result = await response.json();
        
        if (result.success) {
            currentSession = result.session_id;
            userData = result.user;
            localStorage.setItem('session_id', currentSession);
            localStorage.setItem('user_data', JSON.stringify(userData));
            
            // Rediriger vers le dashboard avec la session
            window.location.href = `/dashboard?session_id=${currentSession}`;
        } else {
            alert('Erreur: ' + result.error);
        }
    } catch (error) {
        alert('Erreur de connexion: ' + error.message);
    }
});

// Dashboard
function loadDashboard() {
    if (!currentSession) {
        showPage('home');
        return;
    }
    
    // Charger les données depuis les scripts JSON
    loadUserDataFromPage();
    
    // Mettre à jour l'interface utilisateur
    updateUserInterface();
    
    // Charger les domaines accessibles
    loadDomainButtons();
    
    // Charger le dashboard par défaut
    loadDomainDashboard(currentDomain);
}

function loadUserDataFromPage() {
    try {
        // Charger les données utilisateur depuis les scripts JSON intégrés
        const userDataScript = document.getElementById('user-data');
        const domainNamesScript = document.getElementById('domain-names');
        const accessibleDomainsScript = document.getElementById('accessible-domains');
        
        if (userDataScript && userDataScript.textContent.trim()) {
            userData = JSON.parse(userDataScript.textContent);
        }
        if (domainNamesScript && domainNamesScript.textContent.trim()) {
            domainNames = JSON.parse(domainNamesScript.textContent);
        }
        if (accessibleDomainsScript && accessibleDomainsScript.textContent.trim()) {
            accessibleDomains = JSON.parse(accessibleDomainsScript.textContent);
        }
        
        console.log('Données chargées:', { userData, domainNames, accessibleDomains });
        
        // Si currentDomain n'est pas accessible, prendre le premier domaine accessible
        if (accessibleDomains.length > 0 && !accessibleDomains.includes(currentDomain)) {
            currentDomain = accessibleDomains[0];
        }
        
    } catch (error) {
        console.error('Erreur chargement données:', error);
        // Fallback aux données localStorage
        const savedUserData = localStorage.getItem('user_data');
        if (savedUserData) {
            userData = JSON.parse(savedUserData);
        }
    }
}

function updateUserInterface() {
    if (userData && domainNames) {
        const userRole = userData.role;
        const userName = userData.name;
        const domainName = domainNames[userRole] || userRole;
        
        console.log('Mise à jour interface:', { userName, domainName });
        
        // Mettre à jour la sidebar
        document.getElementById('user-name').textContent = `👋 ${userName}`;
        document.getElementById('user-domain').textContent = `Domaine: ${domainName}`;
        
        // Mettre à jour le header
        document.getElementById('current-user').textContent = userName;
        document.getElementById('current-domain').textContent = domainName;
    } else {
        console.warn('Données utilisateur manquantes pour mise à jour interface');
    }
}

function loadDomainButtons() {
    const domains = {
        finance: { name: "Finance", icon: "💰" },
        marketing: { name: "Marketing", icon: "📈" },
        operations: { name: "Opérations", icon: "⚙️" },
        relations_client: { name: "Relations Client", icon: "👥" },
        direction: { name: "Direction", icon: "🎯" }
    };
    
    const container = document.getElementById('domain-buttons');
    container.innerHTML = '';
    
    // Afficher seulement les domaines accessibles
    if (accessibleDomains.length > 0) {
        accessibleDomains.forEach(domainKey => {
            const domain = domains[domainKey];
            if (domain) {
                const button = document.createElement('button');
                button.className = `domain-btn ${domainKey === currentDomain ? 'active' : ''}`;
                button.innerHTML = `${domain.icon} ${domain.name}`;
                button.onclick = () => switchDomain(domainKey);
                container.appendChild(button);
            }
        });
    } else {
        // Fallback si aucun domaine accessible
        container.innerHTML = '<p style="color: #ccc; text-align: center;">Aucun domaine accessible</p>';
    }
}

function switchDomain(domain) {
    currentDomain = domain;
    loadDomainButtons();
    loadDomainDashboard(domain);
}

function loadDomainDashboard(domain) {
    const domains = {
        finance: { 
            name: "Finance", 
            icon: "💰",
            description: "Dashboard Financier - Analyse des revenus et dépenses",
            powerbiUrl: "https://app.powerbi.com/reportEmbed?reportId=c36ccaaf-fa4c-4ffb-8b66-804883992627&autoAuth=true&ctid=604f1a96-cbe8-43f8-abbf-f8eaf5d85730&actionBarEnabled=true&reportCopilotInEmbed=true"
        },
        marketing: { 
            name: "Marketing", 
            icon: "📈",
            description: "Dashboard Marketing - Performance des campagnes",
            powerbiUrl: "https://app.powerbi.com/reportEmbed?reportId=274989ee-83dc-4e7e-9ac0-0fb78bcc2b3c&autoAuth=true&ctid=604f1a96-cbe8-43f8-abbf-f8eaf5d85730"
        },
        operations: { 
            name: "Opérations", 
            icon: "⚙️",
            description: "Dashboard Opérations - Gestion des chambres et services", 
            powerbiUrl: "https://app.powerbi.com/reportEmbed?reportId=5e045f5c-535e-4430-9de4-242a5e268ed1&autoAuth=true&ctid=604f1a96-cbe8-43f8-abbf-f8eaf5d85730"
        },
        relations_client: { 
            name: "Relations Client", 
            icon: "👥",
            description: "Dashboard Relations Client - Satisfaction et fidélisation",
            powerbiUrl: "https://app.powerbi.com/reportEmbed?reportId=a02fa0a4-c7b2-4182-b220-a77060b29f6f&autoAuth=true&ctid=604f1a96-cbe8-43f8-abbf-f8eaf5d85730"
        },
        direction: { 
            name: "Direction", 
            icon: "🎯",
            description: "Dashboard Direction - Vue d'ensemble de l'hôtel",
            powerbiUrl: "https://app.powerbi.com/reportEmbed?reportId=3c812db6-92a0-4821-ba13-70e9715b65fd&autoAuth=true&ctid=604f1a96-cbe8-43f8-abbf-f8eaf5d85730"
        }
    };
    
    const domainInfo = domains[domain];
    
    if (domainInfo) {
        document.getElementById('dashboard-title').textContent = `${domainInfo.icon} Dashboard ${domainInfo.name}`;
        document.getElementById('powerbi-description').textContent = domainInfo.description;
        document.getElementById('powerbi-frame').src = domainInfo.powerbiUrl;
        document.getElementById('current-domain').textContent = domainInfo.name;
    }
}

function updateAIAssistantHeader() {
    const domains = {
        finance: { name: "Finance", icon: "💰" },
        marketing: { name: "Marketing", icon: "📈" },
        operations: { name: "Opérations", icon: "⚙️" },
        relations_client: { name: "Relations Client", icon: "👥" },
        direction: { name: "Direction", icon: "🎯" }
    };
    
    const domainInfo = domains[currentDomain];
    if (domainInfo) {
        document.getElementById('ai-domain-icon').textContent = domainInfo.icon;
        document.getElementById('ai-domain-name').textContent = `Assistant ${domainInfo.name}`;
    }
}

// Chat IA
document.getElementById('chat-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const input = document.getElementById('chat-input');
    const message = input.value.trim();
    
    if (!message) return;
    
    // Ajouter le message utilisateur
    addChatMessage('user', message);
    input.value = '';
    
    // Envoyer à l'API via le frontend
    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                message: message,
                domain: currentDomain,
                session_id: currentSession
            })
        });
        
        const result = await response.json();
        
        if (result.success) {
            addChatMessage('assistant', result.response);
        } else {
            addChatMessage('assistant', '❌ Erreur: ' + result.error);
        }
    } catch (error) {
        addChatMessage('assistant', '❌ Erreur de connexion: ' + error.message);
    }
});

function addChatMessage(role, content) {
    const container = document.getElementById('chat-container');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${role}-message`;
    messageDiv.innerHTML = `<strong>${role === 'user' ? 'Vous' : 'Assistant'}:</strong><br>${content}`;
    container.appendChild(messageDiv);
    container.scrollTop = container.scrollHeight;
    
    // Sauvegarder dans l'historique
    if (!chatHistory[currentDomain]) {
        chatHistory[currentDomain] = [];
    }
    chatHistory[currentDomain].push({ role, content });
}

function loadChatHistory() {
    const container = document.getElementById('chat-container');
    container.innerHTML = '';
    
    if (chatHistory[currentDomain] && chatHistory[currentDomain].length > 0) {
        chatHistory[currentDomain].forEach(msg => {
            addChatMessage(msg.role, msg.content);
        });
    } else {
        // Message de bienvenue
        const domains = {
            finance: { name: "Finance", icon: "💰" },
            marketing: { name: "Marketing", icon: "📈" },
            operations: { name: "Opérations", icon: "⚙️" },
            relations_client: { name: "Relations Client", icon: "👥" },
            direction: { name: "Direction", icon: "🎯" }
        };
        
        const domainInfo = domains[currentDomain];
        if (domainInfo) {
            addChatMessage('assistant', 
                `👋 Bonjour ! Je suis votre assistant IA spécialisé dans le domaine ${domainInfo.name}. Comment puis-je vous aider aujourd'hui ?`
            );
        }
    }
}

function clearChat() {
    chatHistory[currentDomain] = [];
    loadChatHistory();
}

// Logout
async function logout() {
    if (currentSession) {
        try {
            await fetch(`/api/logout?session_id=${currentSession}`);
        } catch (error) {
            console.error('Erreur logout:', error);
        }
    }
    currentSession = null;
    userData = null;
    localStorage.removeItem('session_id');
    localStorage.removeItem('user_data');
    window.location.href = '/';
}

// Initialisation
document.addEventListener('DOMContentLoaded', function() {
    console.log('Initialisation de l application...');
    
    // Récupérer la session depuis l'URL ou le localStorage
    const urlParams = new URLSearchParams(window.location.search);
    const sessionFromUrl = urlParams.get('session_id');
    
    if (sessionFromUrl) {
        console.log('Session trouvée dans URL:', sessionFromUrl);
        currentSession = sessionFromUrl;
        // Les données utilisateur sont chargées directement depuis le HTML
        showPage('dashboard');
    } else {
        // Vérifier le localStorage
        const savedSession = localStorage.getItem('session_id');
        const savedUserData = localStorage.getItem('user_data');
        
        if (savedSession && savedUserData) {
            console.log('Session trouvée dans localStorage');
            currentSession = savedSession;
            userData = JSON.parse(savedUserData);
            showPage('dashboard');
        } else {
            console.log('Aucune session trouvée, affichage page d accueil');
            showPage('home');
        }
    }
    
    // Fermer les popups en cliquant à l'extérieur
    document.querySelectorAll('.popup-overlay').forEach(popup => {
        popup.addEventListener('click', function(e) {
            if (e.target === this) {
                this.classList.remove('active');
            }
        });
    });
    
    // Fermer les popups avec la touche Échap
    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape') {
            document.querySelectorAll('.popup-overlay').forEach(popup => {
                popup.classList.remove('active');
            });
        }
    });
});
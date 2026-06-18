# 🤖 Agent IA Conversationnel pour Support Client

Une application d'Agent IA conversationnel intelligent pour le support client, alimentée par OpenAI GPT et Streamlit.

## 📋 Caractéristiques

- ✅ **Conversation intelligente** : Utilise GPT-4/GPT-3.5 d'OpenAI
- ✅ **Historique de conversation** : Conservation du contexte dans la session
- ✅ **Interface conviviale** : Interface web moderne avec Streamlit
- ✅ **Gestion d'état** : Mémoire de conversation pendant la session
- ✅ **Support multi-langues** : Français et Anglais
- ✅ **Système de rôle** : Agent configuré comme support client professionnel

## 🛠️ Technologies Utilisées

- **Framework** : Streamlit
- **LLM** : OpenAI API (GPT-4 / GPT-3.5 Turbo)
- **Langage** : Python 3.8+
- **Bibliothèques** : openai, streamlit, python-dotenv

## 📦 Installation

### Prérequis
- Python 3.8 ou supérieur
- Clé API OpenAI

### Étapes

1. **Cloner le repository**
   ```bash
   git clone https://github.com/aminedhib/IA-PROJECT.git
   cd IA-PROJECT
   ```

2. **Créer un environnement virtuel**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Sur Windows: venv\Scripts\activate
   ```

3. **Installer les dépendances**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurer les variables d'environnement**
   ```bash
   cp .env.example .env
   ```
   Éditez `.env` et ajoutez votre clé API OpenAI :
   ```
   OPENAI_API_KEY=sk-...
   ```

## 🚀 Utilisation

Lancer l'application :
```bash
streamlit run app.py
```

Accédez à l'application via `http://localhost:8501`

## 📁 Structure du Projet

```
IA-PROJECT/
├── app.py                 # Application principale Streamlit
├── agent.py              # Logique de l'agent IA
├── requirements.txt      # Dépendances du projet
├── .env.example          # Exemple de fichier .env
├── .gitignore            # Fichiers à ignorer
└── README.md             # Documentation du projet
```

## 🎯 Fonctionnalités Principales

### 1. **Interface Conversationnelle**
- Chat en temps réel avec l'agent IA
- Interface propre et intuitive
- Affichage de l'historique des messages

### 2. **Système de Mémoire**
- Conservation du contexte dans la session
- Historique accessible dans la conversation
- Réinitialisation possible de la conversation

### 3. **Configuration Flexible**
- Sélection du modèle OpenAI
- Ajustement de la température (créativité)
- Personnalisation du système de rôle

### 4. **Gestion des Erreurs**
- Gestion des erreurs API
- Messages d'erreur clairs
- Reconnexion automatique

## 💡 Concepts d'IA Générative

### Agent IA Conversationnel
- **Compréhension du contexte** : L'agent maintient l'historique de conversation
- **Prompt Engineering** : Utilisation d'un system prompt optimisé pour le support client
- **Model LLM** : Intégration avec GPT d'OpenAI pour générer des réponses intelligentes
- **Boucle d'interaction** : Cycle réception → traitement → réponse

### Technologies Utilisées
- **OpenAI API** : Pour accéder aux modèles GPT
- **Streamlit** : Pour l'interface utilisateur interactive
- **Session State** : Pour gérer l'état de la conversation

## 📊 Avantages et Limites

### ✅ Avantages
- Support client 24/7
- Réductions des coûts opérationnels
- Réponses cohérentes et contextualisées
- Évolutif et facile à maintenir

### ⚠️ Limites
- Dépend de la qualité des réponses du LLM
- Peut générer des hallucinations
- Nécessite une clé API OpenAI (coûteux à grande échelle)
- Pas d'accès à des données en temps réel sans intégration

### 🔮 Perspectives
- Intégration avec des bases de données clients
- Ajout de fonctionnalités RAG (Retrieval Augmented Generation)
- Transfert automatique vers agent humain
- Analyse des sentiments des utilisateurs
- Multi-canal (chat web, WhatsApp, Telegram)

## 📝 Exemple d'Utilisation

```
Utilisateur : "Comment puis-je réinitialiser mon mot de passe ?"
Agent : "Pour réinitialiser votre mot de passe, veuillez :
1. Cliquer sur 'Mot de passe oublié' sur la page de connexion
2. Entrer votre adresse email
3. Suivre les instructions dans l'email reçu
..."
```

## 🔐 Sécurité

- Clé API stockée dans `.env` (non commitée)
- Aucune donnée sensible en logs
- Validation des entrées utilisateur

## 📧 Support

Pour des questions ou des problèmes, veuillez ouvrir une issue sur le repository.

## 👨‍💼 Auteur

**Amine Dhib**
- GitHub: [@aminedhib](https://github.com/aminedhib)

## 📅 Date de Présentation

**Samedi 27 Juin 2026** - Validation du Mini-Projet IA Générative

---

**Note** : Ce projet a été développé comme mini-projet pour un cours d'IA Générative.
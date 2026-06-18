import streamlit as st
import os
from dotenv import load_dotenv
from agent import ConversationalAgent

# Charger les variables d'environnement
load_dotenv()

# Configuration de la page
st.set_page_config(
    page_title="🤖 Support Client IA",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Style CSS personnalisé
st.markdown("""
    <style>
    .main-header {
        text-align: center;
        color: #1f77b4;
        margin-bottom: 30px;
    }
    .chat-message {
        padding: 12px;
        border-radius: 8px;
        margin-bottom: 10px;
    }
    .user-message {
        background-color: #e3f2fd;
        border-left: 4px solid #1976d2;
    }
    .assistant-message {
        background-color: #f3e5f5;
        border-left: 4px solid #7b1fa2;
    }
    </style>
""", unsafe_allow_html=True)

# En-tête
st.markdown("<h1 class='main-header'>🤖 Agent IA Conversationnel</h1>", unsafe_allow_html=True)
st.markdown("<h3 class='main-header'>Support Client Intelligent</h3>", unsafe_allow_html=True)

# Barre latérale
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # Modèle OpenAI
    model = st.selectbox(
        "Sélectionner le modèle OpenAI",
        ["gpt-4", "gpt-3.5-turbo"],
        help="Choisir le modèle LLM à utiliser"
    )
    
    # Température
    temperature = st.slider(
        "Température (créativité)",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1,
        help="0 = déterministe, 1 = créatif"
    )
    
    # Bouton réinitialiser
    if st.button("🔄 Réinitialiser la conversation", key="reset_btn"):
        st.session_state.conversation_history = []
        st.success("✅ Conversation réinitialisée!")
    
    st.markdown("---")
    st.markdown("""
    ### 📌 À propos
    - **Projet** : Mini-projet IA Générative
    - **Date** : Juin 2026
    - **Technology** : OpenAI GPT + Streamlit
    """)

# Initialiser l'historique de conversation dans session_state
if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = []

# Initialiser l'agent
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    st.error("❌ Erreur : Clé API OpenAI non trouvée. Veuillez configurer la variable OPENAI_API_KEY.")
    st.stop()

agent = ConversationalAgent(api_key=api_key, model=model, temperature=temperature)

# Afficher l'historique de conversation
st.subheader("💬 Historique de Conversation")
conversation_container = st.container()

with conversation_container:
    for message in st.session_state.conversation_history:
        if message["role"] == "user":
            st.markdown(f"""
            <div class="chat-message user-message">
                <strong>👤 Vous :</strong> {message["content"]}
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="chat-message assistant-message">
                <strong>🤖 Agent :</strong> {message["content"]}
            </div>
            """, unsafe_allow_html=True)

# Entrée utilisateur
st.markdown("---")
user_input = st.text_input(
    "Votre message :",
    placeholder="Tapez votre question ou requête de support...",
    key="user_input"
)

# Traiter l'entrée utilisateur
if user_input:
    # Ajouter le message utilisateur à l'historique
    st.session_state.conversation_history.append({
        "role": "user",
        "content": user_input
    })
    
    # Afficher le message utilisateur
    st.markdown(f"""
    <div class="chat-message user-message">
        <strong>👤 Vous :</strong> {user_input}
    </div>
    """, unsafe_allow_html=True)
    
    # Afficher spinner pendant le traitement
    with st.spinner("🤔 L'agent réfléchit..."):
        try:
            # Obtenir la réponse de l'agent
            response = agent.get_response(
                user_message=user_input,
                conversation_history=st.session_state.conversation_history[:-1]  # Exclure le dernier message
            )
            
            # Ajouter la réponse à l'historique
            st.session_state.conversation_history.append({
                "role": "assistant",
                "content": response
            })
            
            # Afficher la réponse
            st.markdown(f"""
            <div class="chat-message assistant-message">
                <strong>🤖 Agent :</strong> {response}
            </div>
            """, unsafe_allow_html=True)
            
        except Exception as e:
            st.error(f"❌ Erreur lors de la communication avec l'API OpenAI: {str(e)}")
            # Retirer le dernier message de l'historique en cas d'erreur
            st.session_state.conversation_history.pop()
    
    # Réinitialiser l'input
    st.rerun()

# Pied de page
st.markdown("---")
st.markdown("""
<center style="color: gray; font-size: 12px;">
    📱 Agent IA Conversationnel pour Support Client | Projet Mini-Projet IA Générative
</center>
""", unsafe_allow_html=True)
import openai
from typing import List, Dict, Optional

class ConversationalAgent:
    """
    Agent IA Conversationnel pour Support Client
    """
    
    def __init__(self, api_key: str, model: str = "gpt-3.5-turbo", temperature: float = 0.7):
        """
        Initialiser l'agent IA conversationnel
        
        Args:
            api_key (str): Clé API OpenAI
            model (str): Modèle OpenAI à utiliser
            temperature (float): Température pour la génération (0-1)
        """
        self.api_key = api_key
        self.model = model
        self.temperature = temperature
        openai.api_key = api_key
        
        # Définir le rôle de l'agent (system prompt)
        self.system_prompt = """Tu es un agent de support client IA professionnel et empathique. 

Tes responsabilités:
1. Répondre aux questions des clients de manière claire et concise
2. Fournir des solutions pratiques et efficaces
3. Être courtois, professionnel et patient
4. Reconnaître les problèmes et les prendre au sérieux
5. Offrir une escalade vers un agent humain si nécessaire

Directives:
- Utilise un ton ami mais professionnel
- Réponds en français sauf demande contraire
- Fournis des étapes claires et numérotées si applicable
- Reconnais les erreurs si tu ne sais pas répondre
- Propose des alternatives si la solution n'existe pas
"""
    
    def get_response(self, user_message: str, conversation_history: List[Dict] = None) -> str:
        """
        Obtenir une réponse de l'agent IA
        
        Args:
            user_message (str): Message de l'utilisateur
            conversation_history (List[Dict]): Historique de conversation précédent
            
        Returns:
            str: Réponse de l'agent IA
        """
        if conversation_history is None:
            conversation_history = []
        
        # Construire les messages pour l'API OpenAI
        messages = [
            {"role": "system", "content": self.system_prompt}
        ]
        
        # Ajouter l'historique de conversation
        for message in conversation_history:
            messages.append(message)
        
        # Ajouter le message utilisateur actuel
        messages.append({"role": "user", "content": user_message})
        
        try:
            # Appeler l'API OpenAI
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=messages,
                temperature=self.temperature,
                max_tokens=500,
                top_p=0.9
            )
            
            # Extraire la réponse
            assistant_message = response.choices[0].message.content.strip()
            return assistant_message
            
        except openai.error.AuthenticationError:
            raise Exception("❌ Erreur d'authentification: Clé API invalide")
        except openai.error.RateLimitError:
            raise Exception("⏳ Limite de taux atteinte: Trop de requêtes. Veuillez réessayer plus tard.")
        except openai.error.APIError as e:
            raise Exception(f"❌ Erreur API OpenAI: {str(e)}")
    
    def set_temperature(self, temperature: float) -> None:
        """Définir la température de l'agent"""
        if 0 <= temperature <= 1:
            self.temperature = temperature
        else:
            raise ValueError("La température doit être entre 0 et 1")
    
    def set_model(self, model: str) -> None:
        """Changer le modèle OpenAI"""
        valid_models = ["gpt-4", "gpt-3.5-turbo", "gpt-4-turbo"]
        if model in valid_models:
            self.model = model
        else:
            raise ValueError(f"Modèle invalide. Modèles disponibles: {valid_models}")
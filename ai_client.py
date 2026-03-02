"""
Client GPT4Free - Version avec GPT-4 (qui fonctionne)
"""

import g4f

class AIClient:
    """Client pour GPT4Free avec GPT-4"""
    
    def __init__(self):
        print("✅ Client GPT4Free initialisé (modèle: GPT-4)")
        
    def simplify_text(self, text, max_length=3000):
        """Simplifie un texte de cours"""
        
        if len(text) > max_length:
            text = text[:max_length] + "..."
        
        prompt = f"Réécris ce cours simplement avec des mots faciles et des exemples :\n\n{text}"
        
        try:
            # Utilisation de GPT-4 (testé et fonctionnel)
            response = g4f.ChatCompletion.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
            )
            return response
        except Exception as e:
            # Si GPT-4 échoue, on laisse le choix automatique
            try:
                print("⚠️ GPT-4 indisponible, passage en mode auto...")
                response = g4f.ChatCompletion.create(
                    model="",
                    messages=[{"role": "user", "content": prompt}],
                )
                return response
            except Exception as e2:
                return f"❌ Erreur : {e2}"
    
    def generate_exercises(self, text, count=3, max_length=3000):
        """Génère des exercices"""
        
        if len(text) > max_length:
            text = text[:max_length] + "..."
        
        prompt = f"Génère {count} exercices avec corrections sur ce cours :\n\n{text}"
        
        try:
            response = g4f.ChatCompletion.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
            )
            return response
        except Exception as e:
            try:
                response = g4f.ChatCompletion.create(
                    model="",
                    messages=[{"role": "user", "content": prompt}],
                )
                return response
            except Exception as e2:
                return f"❌ Erreur : {e2}"
    
    def generate_quiz(self, text, count=5, max_length=3000):
        """Génère un QCM"""
        
        if len(text) > max_length:
            text = text[:max_length] + "..."
        
        prompt = f"Crée un QCM de {count} questions avec réponses sur ce cours :\n\n{text}"
        
        try:
            response = g4f.ChatCompletion.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
            )
            return response
        except Exception as e:
            try:
                response = g4f.ChatCompletion.create(
                    model="",
                    messages=[{"role": "user", "content": prompt}],
                )
                return response
            except Exception as e2:
                return f"❌ Erreur : {e2}"
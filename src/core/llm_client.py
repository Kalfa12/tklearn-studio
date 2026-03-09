import json
import urllib.request
import urllib.error

class LLMClient:
    def __init__(self, endpoint="http://172.20.10.5:1234/v1/chat/completions"):
        self.endpoint = endpoint
        self.system_prompt = (
            "Tu es un assistant expert en Python et Tkinter, intégré directement dans "
            "un environnement d'exécution dynamique (nommé TkLearn Studio). "
            "L'utilisateur veut gnérer du code Tkinter.\n\n"
            "Règles STRICTES :\n"
            "1. Ne fournis QUE le code Python. AUCUN bloc markdown (pas de ```python). "
            "Aucun texte d'explication avant ou après.\n"
            "2. Ne fais PAS d'import de tkinter (ex: `import tkinter as tk`). "
            "C'est déjà chargé.\n"
            "3. L'application principale est DEJA instanciée sous la variable `root`. "
            "Utilise TOUJOURS `root` comme parent (ex: `tk.Button(root, ...)`).\n"
            "4. N'appelle JAMAIS `root.mainloop()`. Le script est évalué dynamiquement.\n"
            "5. Utilise uniquement `pack()` ou `grid()` selon ta préférence, mais "
            "assure-toi que le composant sera visible.\n"
            "6. Si la demande inclut des actions complexes, utilise des callbacks (fonctions) "
            "standards."
        )

    def generate_code(self, user_prompt):
        """
        Appelle l'API LLM locale de façon bloquante.
        Retourne le code généré sous forme de texte.
        """
        payload = {
            "model": "qwen2.5-7b-instruct-mlx",
            "messages": [
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            "temperature": 0.2,
            "max_tokens": 800
        }

        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(
            self.endpoint,
            data=data,
            headers={"Content-Type": "application/json"}
        )

        try:
            with urllib.request.urlopen(req, timeout=120) as response:
                result = json.loads(response.read().decode("utf-8"))
                content = result["choices"][0]["message"]["content"]
                
                # clean markdown blocks .
                if content.startswith("```python"):
                    content = content[len("```python"):].strip()
                if content.startswith("```"):
                    content = content[len("```"):].strip()
                if content.endswith("```"):
                    content = content[:-len("```")].strip()
                    
                return content
                
        except urllib.error.URLError as e:
            raise Exception(f"Erreur de connexion à l'LLM ({self.endpoint}): {e}")
        except Exception as e:
            raise Exception(f"Erreur inattendue de l'LLM: {e}")

    def explain_code(self, prompt):
        """
        Envoie un prompt d'explication au LLM. Retourne du texte (pas du code).
        """
        payload = {
            "model": "qwen2.5-7b-instruct-mlx",
            "messages": [
                {"role": "system", "content": (
                    "Tu es un professeur de Python et Tkinter. "
                    "Explique le code de manière simple et pédagogique en français. "
                    "Ne génère PAS de code. Fournis uniquement des explications textuelles claires."
                )},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.3,
            "max_tokens": 1000
        }

        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(
            self.endpoint,
            data=data,
            headers={"Content-Type": "application/json"}
        )

        try:
            with urllib.request.urlopen(req, timeout=120) as response:
                result = json.loads(response.read().decode("utf-8"))
                return result["choices"][0]["message"]["content"]
        except urllib.error.URLError as e:
            raise Exception(f"Erreur de connexion à l'LLM ({self.endpoint}): {e}")
        except Exception as e:
            raise Exception(f"Erreur inattendue de l'LLM: {e}")

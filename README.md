# TkLearn Studio

**Environnement d'apprentissage interactif pour Tkinter**

> Projet réalisé dans le cadre du module *Prototypage Digital* — Pr. Brahim BAKKAS

---

## 1. Présentation

TkLearn Studio est un bac à sable pédagogique permettant aux étudiants d'écrire du code Python/Tkinter, de l'exécuter dynamiquement et d'observer le rendu visuel en temps réel, le tout dans une seule interface.

**Principe de fonctionnement :**
1. L'utilisateur saisit ou charge du code dans l'éditeur (gauche).
2. Le bouton **Lancer (F5)** exécute le code dans la zone de prévisualisation (droite).
3. Les erreurs ou messages de succès apparaissent dans la console interne (bas).

---

## 2. Fonctionnalités

### Interface
- **Éditeur de code** avec coloration syntaxique (mots-clés, chaînes, commentaires, nombres, décorateurs)
- **Numéros de ligne** synchronisés avec le défilement
- **Zone de prévisualisation** pour le rendu graphique en temps réel
- **Console interne** pour les messages de succès et les erreurs formatées
- **Barre de statut** affichant la position du curseur (Ligne / Colonne)
- **Thème Sombre / Clair** commutable via le bouton 🌙 ou le menu Outils

### Menus
| Menu | Options |
|---|---|
| **Fichier** | Nouveau, Ouvrir, Enregistrer, Quitter |
| **Édition** | Annuler (Ctrl+Z), Rétablir (Ctrl+Y) |
| **Leçons** | 7 leçons interactives prêtes à l'emploi |
| **Exécution** | Lancer (F5), Réinitialiser l'aperçu |
| **IA** | Générer du code, Corriger le code, Expliquer le code |
| **Outils** | Sélecteur de couleurs, Thème Sombre/Clair |
| **Aide** | À propos |

### Intelligence Artificielle (LLM local)
- **✨ Générer IA** — Décrit ce que vous voulez et l'IA génère le code Tkinter
- **🔧 Corriger IA** — Envoie le code + l'erreur au LLM pour correction automatique (avec commentaires `# CORRIGÉ`)
- **💡 Expliquer IA** — Affiche une explication pédagogique ligne par ligne dans une fenêtre dédiée

### Leçons intégrées
1. **Labels** — Polices, couleurs, tailles et reliefs
2. **Boutons** — Callbacks avec `command` et fonctions lambda
3. **Entry** — Récupération de texte via `.get()`
4. **Grid Layout** — Placement avec `.grid(row, column)`
5. **Canvas** — Dessins de formes et texte
6. **Listbox** — Liste sélectionnable avec supression
7. **Événements** — Binding clavier/souris (`<Enter>`, `<KeyPress>`, `<Button-1>`)

---

## 3. Structure du Projet

```text
tklearn_studio/
├── main.py                     # Point d'entrée principal
├── README.md                   # Ce fichier
├── requirements.txt            # Dépendances (stdlib uniquement)
│
├── assets/                     # Ressources (icônes, images)
├── lessons/                    # 7 leçons prêtes à l'emploi
│   ├── lesson_label.py
│   ├── lesson_button.py
│   ├── lesson_entry.py
│   ├── lesson_grid.py
│   ├── lesson_canvas.py
│   ├── lesson_listbox.py
│   └── lesson_events.py
│
└── src/
    ├── core/                   # Logique métier
    │   ├── executor.py         # Moteur d'exécution dynamique (exec)
    │   ├── file_manager.py     # Gestion des fichiers (Ouvrir/Sauvegarder)
    │   ├── lesson_loader.py    # Chargement des leçons
    │   └── llm_client.py       # Client API pour le LLM local
    │
    ├── ui/                     # Composants visuels
    │   ├── editor.py           # Éditeur avec coloration syntaxique
    │   ├── preview.py          # Zone de prévisualisation
    │   ├── console.py          # Console interne
    │   └── menus.py            # Barre de menus
    │
    └── utils/                  # Utilitaires
        ├── constants.py        # Constantes et thèmes
        └── helpers.py          # Fonctions utilitaires
```

---

## 4. Comment lancer

```bash
python3 tklearn_studio/main.py
```

> **Aucune dépendance externe requise.** L'application utilise uniquement la bibliothèque standard Python (tkinter, threading, urllib, json, etc.).

---

## 5. Moteur d'Exécution

Le cœur de l'application repose sur `exec(code, {"root": preview_area, "tk": tk})` :
- La variable `root` est injectée comme référence vers la zone de prévisualisation
- Le module `tk` est injecté pour permettre l'utilisation de `tk.Label()`, `tk.Button()`, etc.
- Les erreurs sont interceptées via `try/except` et formatées avec `traceback` dans la console
- La sortie standard (`print()`) est redirigée vers la console interne

> ⚠️ La fonction `exec()` est utilisée à des fins pédagogiques dans un contexte local. En production, cette approche nécessiterait des mesures de sécurité supplémentaires.

---

## 6. Configuration IA

L'intégration IA se connecte à un serveur LLM local (ex: LM Studio) :
- **Endpoint** : `http://172.20.10.5:1234/v1/chat/completions`
- **Modèle** : `qwen2.5-7b-instruct-mlx`
- **Timeout** : 120 secondes

Pour modifier ces paramètres, éditez `src/core/llm_client.py`.

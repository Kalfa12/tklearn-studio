import tkinter as tk
from tkinter import colorchooser, messagebox


def create_menus(app):
    menubar = tk.Menu(app.root)

    # 1. Fichier
    file_menu = tk.Menu(menubar, tearoff=0)
    file_menu.add_command(label="Nouveau", command=app.file_manager.new_file, accelerator="Ctrl+N")
    file_menu.add_command(label="Ouvrir", command=app.file_manager.open_file, accelerator="Ctrl+O")
    file_menu.add_command(label="Enregistrer", command=app.file_manager.save_file, accelerator="Ctrl+S")
    file_menu.add_separator()
    file_menu.add_command(label="Quitter", command=app.root.quit, accelerator="Ctrl+Q")
    menubar.add_cascade(label="Fichier", menu=file_menu)

    # 2. Édition
    edit_menu = tk.Menu(menubar, tearoff=0)
    edit_menu.add_command(label="Annuler", command=lambda: app.editor.text_area.edit_undo(), accelerator="Ctrl+Z")
    edit_menu.add_command(label="Rétablir", command=lambda: app.editor.text_area.edit_redo(), accelerator="Ctrl+Y")
    menubar.add_cascade(label="Édition", menu=edit_menu)

    # 3. Leçons
    lessons_menu = tk.Menu(menubar, tearoff=0)
    lessons_menu.add_command(label="Fenêtre vide", command=app.lesson_loader.load_empty)
    lessons_menu.add_separator()
    lessons_menu.add_command(label="Labels", command=lambda: app.lesson_loader.load_lesson("lesson_label.py"))
    lessons_menu.add_command(label="Bouton simple", command=lambda: app.lesson_loader.load_lesson("lesson_button.py"))
    lessons_menu.add_command(label="Champ de saisie", command=lambda: app.lesson_loader.load_lesson("lesson_entry.py"))
    lessons_menu.add_command(label="Placement avec grid", command=lambda: app.lesson_loader.load_lesson("lesson_grid.py"))
    lessons_menu.add_separator()
    lessons_menu.add_command(label="Canvas (dessin)", command=lambda: app.lesson_loader.load_lesson("lesson_canvas.py"))
    lessons_menu.add_command(label="Listbox", command=lambda: app.lesson_loader.load_lesson("lesson_listbox.py"))
    lessons_menu.add_command(label="Événements (bind)", command=lambda: app.lesson_loader.load_lesson("lesson_events.py"))
    menubar.add_cascade(label="Leçons", menu=lessons_menu)

    # 4. Exécution
    exec_menu = tk.Menu(menubar, tearoff=0)
    exec_menu.add_command(label="Lancer", command=app.execute_code, accelerator="F5")
    exec_menu.add_command(label="Réinitialiser l'aperçu", command=app.preview.clear)
    menubar.add_cascade(label="Exécution", menu=exec_menu)

    # 5. IA
    ai_menu = tk.Menu(menubar, tearoff=0)
    ai_menu.add_command(label="Générer du code", command=app.ask_llm)
    ai_menu.add_command(label="Corriger le code", command=app.fix_with_llm)
    ai_menu.add_command(label="Expliquer le code", command=app.explain_with_llm)
    menubar.add_cascade(label="IA", menu=ai_menu)

    # 6. Outils
    def pick_color():
        color = colorchooser.askcolor(title="Sélecteur de couleurs")
        if color[1]:
            app.console.append_message(f"Couleur sélectionnée : {color[1]}", "info")

    tools_menu = tk.Menu(menubar, tearoff=0)
    tools_menu.add_command(label="Sélecteur de couleurs", command=pick_color)
    tools_menu.add_separator()
    tools_menu.add_command(label="Thème Sombre/Clair", command=app.toggle_theme)
    menubar.add_cascade(label="Outils", menu=tools_menu)

    # 7. Aide
    help_menu = tk.Menu(menubar, tearoff=0)
    help_menu.add_command(
        label="À propos",
        command=lambda: messagebox.showinfo(
            "À propos",
            "TkLearn Studio v2.0\n\n"
            "Un environnement d'apprentissage interactif pour Tkinter.\n\n"
            "Fonctionnalités :\n"
            "• Éditeur avec coloration syntaxique\n"
            "• Prévisualisation en temps réel\n"
            "• Console interne\n"
            "• Intégration IA locale\n"
            "• Thème sombre/clair\n"
            "• 7 leçons interactives"
        )
    )
    menubar.add_cascade(label="Aide", menu=help_menu)

    app.root.config(menu=menubar)

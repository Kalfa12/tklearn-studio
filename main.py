import tkinter as tk
from tkinter import ttk, simpledialog
import threading

from src.ui.editor import CodeEditor
from src.ui.preview import PreviewArea
from src.ui.console import ConsoleArea
from src.ui.menus import create_menus

from src.core.executor import Executor
from src.core.file_manager import FileManager
from src.core.lesson_loader import LessonLoader
from src.core.llm_client import LLMClient


class TkLearnStudio:
    def __init__(self, root):
        self.root = root
        self.root.title("TkLearn Studio")
        self.root.geometry("1100x750")
        self.is_dark = True

        self.setup_ui()
        self.setup_core()
        self.setup_bindings()

    def setup_ui(self):
        # -- Toolbar --
        self.toolbar_frame = tk.Frame(self.root, bd=1, relief="raised")
        self.toolbar_frame.pack(side="top", fill="x")

        # Left buttons
        tk.Button(self.toolbar_frame, text="▶ Lancer (F5)", command=self.execute_code).pack(side="left", padx=2, pady=2)
        tk.Button(self.toolbar_frame, text="🗑 Effacer", command=self.clear_all).pack(side="left", padx=2, pady=2)
        tk.Button(self.toolbar_frame, text="💾 Sauvegarder", command=self.save_file).pack(side="left", padx=2, pady=2)
        tk.Button(self.toolbar_frame, text="📖 Leçons", command=self.show_lessons).pack(side="left", padx=2, pady=2)

        # Right buttons (AI features)
        tk.Button(self.toolbar_frame, text="🌙 Thème", command=self.toggle_theme).pack(side="right", padx=2, pady=2)
        tk.Button(self.toolbar_frame, text="✨ Générer IA", command=self.ask_llm, bg="#e1bee7").pack(side="right", padx=2, pady=2)
        tk.Button(self.toolbar_frame, text="🔧 Corriger IA", command=self.fix_with_llm, bg="#ffcdd2").pack(side="right", padx=2, pady=2)
        tk.Button(self.toolbar_frame, text="💡 Expliquer IA", command=self.explain_with_llm, bg="#c8e6c9").pack(side="right", padx=2, pady=2)

        # -- Main PanedWindow (Vertical separation between Top and Console) --
        self.main_paned = tk.PanedWindow(self.root, orient="vertical", sashrelief="raised")
        self.main_paned.pack(fill="both", expand=True, padx=5, pady=5)

        # -- Top PanedWindow (Horizontal separation between Editor and Preview) --
        self.top_paned = tk.PanedWindow(self.main_paned, orient="horizontal", sashrelief="raised")
        self.main_paned.add(self.top_paned, stretch="always")

        # Editor
        self.editor_frame = tk.LabelFrame(self.top_paned, text="Zone d'édition du code")
        self.editor = CodeEditor(self.editor_frame)
        self.editor.pack(fill="both", expand=True)
        self.top_paned.add(self.editor_frame, stretch="always", minsize=350)

        # Preview
        self.preview_frame = tk.LabelFrame(self.top_paned, text="Zone de prévisualisation")
        self.preview = PreviewArea(self.preview_frame)
        self.preview.pack(fill="both", expand=True, padx=5, pady=5)
        self.top_paned.add(self.preview_frame, stretch="always", minsize=300)

        # -- Console --
        self.console_frame = tk.LabelFrame(self.main_paned, text="Console interne / retour d'exécution")
        self.console = ConsoleArea(self.console_frame)
        self.console.pack(fill="both", expand=True)
        self.main_paned.add(self.console_frame, stretch="never", minsize=100)

        # -- Status Bar --
        self.status_bar = tk.Label(
            self.root, text="Ligne: 1  |  Col: 0  |  Prêt",
            bd=1, relief="sunken", anchor="w", padx=10
        )
        self.status_bar.pack(side="bottom", fill="x")

        # Register editor change callback
        self.editor.set_on_change(self._update_status_bar)
        self.editor.text_area.bind("<ButtonRelease-1>", lambda e: self._update_status_bar())
        self.editor.text_area.bind("<KeyRelease>", lambda e: self._update_status_bar())

    def setup_core(self):
        self.executor = Executor(self.preview, self.console)
        self.file_manager = FileManager(self)
        self.lesson_loader = LessonLoader(self)
        self.llm_client = LLMClient()

        create_menus(self)

        # Initial focus
        self.editor.text_area.focus_set()

    def setup_bindings(self):
        self.root.bind("<F5>", lambda e: self.execute_code())
        self.root.bind("<Control-n>", lambda e: self.file_manager.new_file())
        self.root.bind("<Control-o>", lambda e: self.file_manager.open_file())
        self.root.bind("<Control-s>", lambda e: self.file_manager.save_file())
        self.root.bind("<Control-q>", lambda e: self.root.quit())
        self.root.bind("<Control-z>", lambda e: self.editor.text_area.edit_undo())
        self.root.bind("<Control-y>", lambda e: self.editor.text_area.edit_redo())

    # ==================== Core Actions ====================

    def execute_code(self):
        code_str = self.editor.get_code()
        self.executor.execute_code(code_str)

    def clear_all(self):
        self.editor.clear()
        self.preview.clear()
        self.console.clear()

    def save_file(self):
        self.file_manager.save_file()

    # ==================== Theme Toggle ====================

    def toggle_theme(self):
        self.is_dark = not self.is_dark
        self.editor.toggle_theme()
        self.console.toggle_theme()

        if self.is_dark:
            bg, fg = "#2b2b2b", "#e0e0e0"
            self.preview.config(bg="#3c3c3c")
        else:
            bg, fg = "#f5f5f5", "#212121"
            self.preview.config(bg="#f0f0f0")

        self.toolbar_frame.config(bg=bg)
        self.status_bar.config(bg=bg, fg=fg)
        self.editor_frame.config(bg=bg, fg=fg)
        self.preview_frame.config(bg=bg, fg=fg)
        self.console_frame.config(bg=bg, fg=fg)

    # ==================== Status Bar ====================

    def _update_status_bar(self):
        line, col = self.editor.get_cursor_position()
        self.status_bar.config(text=f"Ligne: {line}  |  Col: {col}  |  Prêt")

    # ==================== Lessons Popup ====================

    def show_lessons(self):
        popup = tk.Menu(self.root, tearoff=0)
        popup.add_command(label="Fenêtre vide", command=self.lesson_loader.load_empty)
        popup.add_separator()
        popup.add_command(label="Labels", command=lambda: self.lesson_loader.load_lesson("lesson_label.py"))
        popup.add_command(label="Bouton simple", command=lambda: self.lesson_loader.load_lesson("lesson_button.py"))
        popup.add_command(label="Champ de saisie", command=lambda: self.lesson_loader.load_lesson("lesson_entry.py"))
        popup.add_command(label="Placement avec grid", command=lambda: self.lesson_loader.load_lesson("lesson_grid.py"))
        popup.add_separator()
        popup.add_command(label="Canvas (dessin)", command=lambda: self.lesson_loader.load_lesson("lesson_canvas.py"))
        popup.add_command(label="Listbox", command=lambda: self.lesson_loader.load_lesson("lesson_listbox.py"))
        popup.add_command(label="Événements (bind)", command=lambda: self.lesson_loader.load_lesson("lesson_events.py"))

        x = self.root.winfo_pointerx()
        y = self.root.winfo_pointery()
        popup.tk_popup(x, y)

    # ==================== LLM: Generate ====================

    def ask_llm(self):
        prompt = simpledialog.askstring(
            "Générer avec l'IA",
            "Que voulez-vous créer en Tkinter ?\n(Ex: Un bouton rouge qui dit Bonjour)"
        )
        if not prompt:
            return

        self.console.append_message(f"IA: Génération pour : '{prompt}'...", "info")
        self.editor.clear()
        self.editor.set_code("# Génération en cours... Veuillez patienter.\n")

        threading.Thread(target=self._fetch_llm_response, args=(prompt,), daemon=True).start()

    def _fetch_llm_response(self, prompt):
        try:
            generated_code = self.llm_client.generate_code(prompt)
            self.root.after(0, self._on_llm_success, generated_code)
        except Exception as e:
            self.root.after(0, self._on_llm_error, str(e))

    def _on_llm_success(self, code):
        self.editor.set_code(code)
        self.console.append_message("IA: Code généré avec succès !", "success")

    def _on_llm_error(self, error_msg):
        self.editor.set_code(f"# Erreur lors de la génération avec l'IA.\n# {error_msg}")
        self.console.append_message(f"IA Erreur: {error_msg}", "error")

    # ==================== LLM: Fix Code ====================

    def fix_with_llm(self):
        code = self.editor.get_code().strip()
        error = self.console.get_last_error()

        if not code:
            self.console.append_message("IA Correction: Aucun code à corriger.", "info")
            return
        if not error:
            self.console.append_message("IA Correction: Aucune erreur détectée dans la console.", "info")
            return

        fix_prompt = (
            f"Corrige ce code Python/Tkinter :\n\n{code}\n\n"
            f"Il produit l'erreur suivante :\n{error}\n\n"
            "Retourne uniquement le code corrigé. "
            "Ajoute un commentaire '# CORRIGÉ: ...' à côté de chaque ligne que tu as modifiée, "
            "expliquant brièvement pourquoi cette partie ne fonctionnait pas et ce que tu as changé."
        )
        self.console.append_message("IA: Correction en cours...", "info")
        self.editor.set_code("# Correction en cours... Veuillez patienter.\n")
        threading.Thread(target=self._fetch_llm_response, args=(fix_prompt,), daemon=True).start()

    # ==================== LLM: Explain Code ====================

    def explain_with_llm(self):
        code = self.editor.get_code().strip()
        if not code:
            self.console.append_message("IA Explication: Aucun code à expliquer.", "info")
            return

        explain_prompt = (
            f"Explique ce code Python/Tkinter de manière simple et pédagogique, "
            f"en français, ligne par ligne :\n\n{code}"
        )
        self.console.append_message("IA: Explication en cours...", "info")
        threading.Thread(target=self._fetch_explain, args=(explain_prompt,), daemon=True).start()

    def _fetch_explain(self, prompt):
        try:
            explanation = self.llm_client.explain_code(prompt)
            self.root.after(0, self._on_explain_success, explanation)
        except Exception as e:
            self.root.after(0, self._on_llm_error, str(e))

    def _on_explain_success(self, explanation):
        self.console.append_message("IA: Explication prête (fenêtre ouverte).", "success")
        
        # Create a dedicated popup window for the explanation
        popup = tk.Toplevel(self.root)
        popup.title("💡 Explication IA")
        popup.geometry("700x500")
        popup.configure(bg="#1a1a2e")
        
        # Header
        header = tk.Label(
            popup, text="── Explication IA ──",
            font=("Arial", 14, "bold"), bg="#1a1a2e", fg="#90caf9", pady=10
        )
        header.pack(fill="x")
        
        # Scrollable text area
        text_frame = tk.Frame(popup, bg="#1a1a2e")
        text_frame.pack(fill="both", expand=True, padx=15, pady=(0, 10))
        
        text_widget = tk.Text(
            text_frame, wrap="word", font=("Courier", 11),
            bg="#16213e", fg="#e0e0e0", relief="flat",
            padx=15, pady=15, spacing2=4
        )
        scrollbar = tk.Scrollbar(text_frame, command=text_widget.yview)
        text_widget.configure(yscrollcommand=scrollbar.set)
        
        scrollbar.pack(side="right", fill="y")
        text_widget.pack(side="left", fill="both", expand=True)
        
        # Insert the explanation text
        text_widget.insert("1.0", explanation)
        text_widget.config(state="disabled")
        
        # Close button
        btn_close = tk.Button(
            popup, text="Fermer", command=popup.destroy,
            font=("Arial", 11), bg="#0f3460", fg="white",
            activebackground="#1a1a5e", activeforeground="white",
            relief="flat", padx=20, pady=5
        )
        btn_close.pack(pady=(0, 15))


if __name__ == "__main__":
    root = tk.Tk()
    app = TkLearnStudio(root)
    root.mainloop()

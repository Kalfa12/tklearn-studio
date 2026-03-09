import os

class LessonLoader:
    def __init__(self, app):
        self.app = app
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        self.lessons_dir = os.path.join(base_dir, "lessons")

    def load_lesson(self, lesson_filename):
        filepath = os.path.join(self.lessons_dir, lesson_filename)
        if not os.path.exists(filepath):
            self.app.console.append_message(f"Leçon introuvable ({lesson_filename})", "error")
            return
            
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
            self.app.editor.set_code(content)
            self.app.console.append_message(f"Leçon chargée : {lesson_filename}", "info")
        except Exception as e:
            self.app.console.append_message(f"Erreur de chargement: {e}", "error")

    def load_empty(self):
        self.app.editor.clear()
        self.app.console.append_message("Prêt pour de nouvelles expérimentations.", "info")

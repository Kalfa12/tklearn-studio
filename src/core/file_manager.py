from tkinter import filedialog, messagebox

class FileManager:
    def __init__(self, app):
        self.app = app
        
    def new_file(self):
        self.app.editor.clear()
        self.app.console.clear()
        self.app.preview.clear()

    def open_file(self):
        filepath = filedialog.askopenfilename(
            defaultextension=".py",
            filetypes=[("Fichiers Python", "*.py"), ("Tous les fichiers", "*.*")]
        )
        if not filepath:
            return
        
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
            self.app.editor.set_code(content)
            self.app.console.append_message(f"Fichier ouvert : {filepath}", "info")
        except Exception as e:
            messagebox.showerror("Erreur d'ouverture", f"Impossible d'ouvrir le fichier:\n{e}")

    def save_file(self):
        filepath = filedialog.asksaveasfilename(
            defaultextension=".py",
            filetypes=[("Fichiers Python", "*.py"), ("Tous les fichiers", "*.*")]
        )
        if not filepath:
            return
            
        try:
            content = self.app.editor.get_code()
            # Removing the trailing newline text widget adds by default if desired, but fine for now.
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)
            self.app.console.append_message(f"Fichier sauvegardé : {filepath}", "success")
        except Exception as e:
            messagebox.showerror("Erreur de sauvegarde", f"Impossible de sauvegarder le fichier:\n{e}")

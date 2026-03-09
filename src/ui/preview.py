import tkinter as tk

class PreviewArea(tk.Frame):
    def __init__(self, parent, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.config(bg="#f0f0f0", bd=2, relief="sunken")

    def clear(self):
        """Destroy all children widgets in the preview area."""
        for child in self.winfo_children():
            child.destroy()

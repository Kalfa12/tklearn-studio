import tkinter as tk
from tkinter import font


class ConsoleArea(tk.Frame):
    def __init__(self, parent, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)

        self.is_dark = True  # Track current theme
        self.console_font = font.Font(family="Courier", size=10)

        self.text_area = tk.Text(
            self, font=self.console_font, height=8,
            wrap="word", state="disabled"
        )
        self.vsb = tk.Scrollbar(self, orient="vertical", command=self.text_area.yview)
        self.text_area.configure(yscrollcommand=self.vsb.set)

        self.text_area.grid(row=0, column=0, sticky="nsew")
        self.vsb.grid(row=0, column=1, sticky="ns")

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Tags for colored text
        self.text_area.tag_config("error", foreground="#f44336")
        self.text_area.tag_config("success", foreground="#4caf50")
        self.text_area.tag_config("info", foreground="#2196f3")

        self._apply_theme()

    def _apply_theme(self):
        if self.is_dark:
            self.text_area.config(bg="#1a1a2e", fg="#e0e0e0")
            self.text_area.tag_config("info", foreground="#90caf9")
        else:
            self.text_area.config(bg="#fafafa", fg="#212121")
            self.text_area.tag_config("info", foreground="#1565c0")

    def toggle_theme(self):
        self.is_dark = not self.is_dark
        self._apply_theme()

    def append_message(self, message, msg_type="info"):
        self.text_area.config(state="normal")
        self.text_area.insert(tk.END, message + "\n", msg_type)
        self.text_area.see(tk.END)
        self.text_area.config(state="disabled")

    def clear(self):
        self.text_area.config(state="normal")
        self.text_area.delete("1.0", tk.END)
        self.text_area.config(state="disabled")

    def get_last_error(self):
        """Return the last error message from the console (used by AI Fix feature)."""
        content = self.text_area.get("1.0", tk.END).strip()
        # Find the last error block
        lines = content.split("\n")
        error_lines = []
        in_error = False
        for line in reversed(lines):
            if "Erreur" in line or "Traceback" in line or "Error" in line:
                in_error = True
            if in_error:
                error_lines.insert(0, line)
            if in_error and line.strip() == "":
                break
        return "\n".join(error_lines) if error_lines else ""

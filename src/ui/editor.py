import tkinter as tk
from tkinter import font
import re

# Python keyword categories for syntax highlighting
KEYWORDS = [
    'False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await',
    'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except',
    'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is',
    'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return',
    'try', 'while', 'with', 'yield'
]

BUILTINS = [
    'print', 'range', 'len', 'int', 'str', 'float', 'list', 'dict',
    'tuple', 'set', 'bool', 'type', 'input', 'open', 'super', 'self',
    'enumerate', 'zip', 'map', 'filter', 'sorted', 'reversed', 'abs',
    'max', 'min', 'sum', 'round', 'isinstance', 'hasattr', 'getattr'
]


class CodeEditor(tk.Frame):
    def __init__(self, parent, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)

        self.is_dark = True  # Start in dark mode

        # Configure fonts
        self.code_font = font.Font(family="Courier", size=12)

        # --- Line Numbers ---
        self.line_numbers = tk.Text(
            self, width=4, padx=4, takefocus=0, border=0,
            state="disabled", wrap="none",
            font=self.code_font
        )

        # --- Code Text Area ---
        self.text_area = tk.Text(
            self, font=self.code_font, undo=True, wrap="none",
            insertbackground="white", tabs=self.code_font.measure("    ")
        )

        # --- Scrollbars ---
        self.vsb = tk.Scrollbar(self, orient="vertical", command=self._on_scroll)
        self.hsb = tk.Scrollbar(self, orient="horizontal", command=self.text_area.xview)
        self.text_area.configure(yscrollcommand=self._on_text_scroll, xscrollcommand=self.hsb.set)

        # Layout
        self.line_numbers.grid(row=0, column=0, sticky="ns")
        self.text_area.grid(row=0, column=1, sticky="nsew")
        self.vsb.grid(row=0, column=2, sticky="ns")
        self.hsb.grid(row=1, column=1, sticky="ew")

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        # --- Syntax Highlighting Tags ---
        self._setup_tags()

        # Apply initial theme
        self._apply_theme()

        # Bind events for live updates
        self.text_area.bind("<KeyRelease>", self._on_key_release)
        self.text_area.bind("<Return>", self._on_key_release)
        self.text_area.bind("<BackSpace>", self._on_key_release)
        self.text_area.bind("<<Modified>>", self._on_modified)
        self.text_area.bind("<Configure>", lambda e: self._update_line_numbers())

        # Track modified state for status bar
        self._modified = False
        self._on_change_callback = None

    def _setup_tags(self):
        """Configure text tags for syntax highlighting."""
        self.text_area.tag_config("keyword", foreground="#569cd6")
        self.text_area.tag_config("builtin", foreground="#dcdcaa")
        self.text_area.tag_config("string", foreground="#ce9178")
        self.text_area.tag_config("comment", foreground="#6a9955")
        self.text_area.tag_config("number", foreground="#b5cea8")
        self.text_area.tag_config("decorator", foreground="#c586c0")

    def _apply_theme(self):
        """Apply dark or light theme to editor and line numbers."""
        if self.is_dark:
            bg, fg, ln_bg, ln_fg = "#1e1e1e", "#d4d4d4", "#2a2a2a", "#858585"
            self.text_area.config(insertbackground="white", selectbackground="#264f78")
        else:
            bg, fg, ln_bg, ln_fg = "#ffffff", "#1e1e1e", "#f0f0f0", "#999999"
            self.text_area.config(insertbackground="black", selectbackground="#add6ff")
            # Re-configure tag colors for light mode
            self.text_area.tag_config("keyword", foreground="#0000ff")
            self.text_area.tag_config("builtin", foreground="#795e26")
            self.text_area.tag_config("string", foreground="#a31515")
            self.text_area.tag_config("comment", foreground="#008000")
            self.text_area.tag_config("number", foreground="#098658")
            self.text_area.tag_config("decorator", foreground="#af00db")

        self.text_area.config(bg=bg, fg=fg)
        self.line_numbers.config(bg=ln_bg, fg=ln_fg)

        if self.is_dark:
            # Re-apply dark tag colors
            self.text_area.tag_config("keyword", foreground="#569cd6")
            self.text_area.tag_config("builtin", foreground="#dcdcaa")
            self.text_area.tag_config("string", foreground="#ce9178")
            self.text_area.tag_config("comment", foreground="#6a9955")
            self.text_area.tag_config("number", foreground="#b5cea8")
            self.text_area.tag_config("decorator", foreground="#c586c0")

    def toggle_theme(self):
        """Switch between dark and light mode."""
        self.is_dark = not self.is_dark
        self._apply_theme()
        self._highlight_syntax()

    def _on_scroll(self, *args):
        """Sync scrollbar between text area and line numbers."""
        self.text_area.yview(*args)
        self.line_numbers.yview(*args)

    def _on_text_scroll(self, first, last):
        """Sync line numbers scroll when text area scrolls."""
        self.vsb.set(first, last)
        self.line_numbers.yview_moveto(first)

    def _on_key_release(self, event=None):
        self._update_line_numbers()
        self._highlight_syntax()
        if self._on_change_callback:
            self._on_change_callback()

    def _on_modified(self, event=None):
        if self.text_area.edit_modified():
            self._modified = True
            self.text_area.edit_modified(False)
            self._update_line_numbers()
            if self._on_change_callback:
                self._on_change_callback()

    def set_on_change(self, callback):
        """Register a callback for text changes (used by status bar)."""
        self._on_change_callback = callback

    def _update_line_numbers(self):
        """Redraw line numbers to match current line count."""
        self.line_numbers.config(state="normal")
        self.line_numbers.delete("1.0", tk.END)

        line_count = int(self.text_area.index("end-1c").split(".")[0])
        line_numbers_str = "\n".join(str(i) for i in range(1, line_count + 1))
        self.line_numbers.insert("1.0", line_numbers_str)
        self.line_numbers.config(state="disabled")

        # Sync scroll position
        self.line_numbers.yview_moveto(self.text_area.yview()[0])

    def _highlight_syntax(self):
        """Apply syntax highlighting to the entire text content."""
        content = self.text_area.get("1.0", tk.END)

        # Remove all previous tags
        for tag in ("keyword", "builtin", "string", "comment", "number", "decorator"):
            self.text_area.tag_remove(tag, "1.0", tk.END)

        # --- Comments (# ...) ---
        for match in re.finditer(r'#[^\n]*', content):
            self._apply_tag("comment", match)

        # --- Strings (triple-quoted first, then single/double) ---
        for match in re.finditer(r'(\"\"\"[\s\S]*?\"\"\"|\'\'\'[\s\S]*?\'\'\')', content):
            self._apply_tag("string", match)
        for match in re.finditer(r'(\"(?:[^\"\\]|\\.)*\"|\'(?:[^\'\\]|\\.)*\')', content):
            self._apply_tag("string", match)

        # --- Keywords ---
        for word in KEYWORDS:
            for match in re.finditer(r'\b' + word + r'\b', content):
                self._apply_tag("keyword", match)

        # --- Builtins ---
        for word in BUILTINS:
            for match in re.finditer(r'\b' + word + r'\b', content):
                self._apply_tag("builtin", match)

        # --- Numbers ---
        for match in re.finditer(r'\b\d+\.?\d*\b', content):
            self._apply_tag("number", match)

        # --- Decorators ---
        for match in re.finditer(r'@\w+', content):
            self._apply_tag("decorator", match)

    def _apply_tag(self, tag_name, match):
        """Apply a tag to a region identified by a regex match object."""
        start = match.start()
        end = match.end()
        start_idx = f"1.0+{start}c"
        end_idx = f"1.0+{end}c"
        self.text_area.tag_add(tag_name, start_idx, end_idx)

    # ------- Public API -------

    def get_code(self):
        return self.text_area.get("1.0", tk.END)

    def set_code(self, code_str):
        self.text_area.delete("1.0", tk.END)
        self.text_area.insert("1.0", code_str)
        self._update_line_numbers()
        self._highlight_syntax()

    def clear(self):
        self.text_area.delete("1.0", tk.END)
        self._update_line_numbers()

    def get_cursor_position(self):
        """Return (line, col) of current cursor position."""
        pos = self.text_area.index(tk.INSERT)
        line, col = pos.split(".")
        return int(line), int(col)

import tkinter as tk
import traceback
import sys
import io

class Executor:
    def __init__(self, preview_area, console_area):
        self.preview_area = preview_area
        self.console_area = console_area

    def execute_code(self, code_str):
        self.console_area.clear()
        self.preview_area.clear()
        
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        redirected_output = io.StringIO()
        sys.stdout = redirected_output
        sys.stderr = redirected_output
        
        try:
            # We provide `root` and `tk` as the global variables for the exec environment
            globals_dict = {"root": self.preview_area, "tk": tk}
            exec(code_str, globals_dict, globals_dict)
            
            output = redirected_output.getvalue()
            if output:
                self.console_area.append_message(output.strip(), "info")
            self.console_area.append_message("Exécution terminée avec succès.", "success")
            
        except Exception as e:
            err = traceback.format_exc()
            self.console_area.append_message(f"Erreur d'exécution:\n{err}", "error")
        finally:
            sys.stdout = old_stdout
            sys.stderr = old_stderr
            redirected_output.close()

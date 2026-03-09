# Leçon : Les Événements (Event Binding)
# Tkinter permet de réagir aux actions de l'utilisateur : clavier, souris, etc.

# Un Label qui réagit aux événements
lbl = tk.Label(root, text="Passez la souris ici !", font=("Arial", 14), bg="lightgray", padx=20, pady=20)
lbl.pack(pady=20)

# Événement : Entrée de la souris
def entree_souris(event):
    lbl.config(bg="lightgreen", text="Souris détectée !")

# Événement : Sortie de la souris
def sortie_souris(event):
    lbl.config(bg="lightgray", text="Passez la souris ici !")

lbl.bind("<Enter>", entree_souris)
lbl.bind("<Leave>", sortie_souris)

# ---- Détection de touches du clavier ----
lbl_touche = tk.Label(root, text="Appuyez sur une touche...", font=("Arial", 12), bg="#e3f2fd", padx=10, pady=10)
lbl_touche.pack(pady=10)

def touche_pressee(event):
    lbl_touche.config(text=f"Touche pressée : {event.keysym} (code: {event.keycode})")

# On doit bind sur root pour capturer les touches globalement
root.bind("<KeyPress>", touche_pressee)

# ---- Détection du clic souris avec position ----
lbl_clic = tk.Label(root, text="Cliquez quelque part dans cette zone", font=("Arial", 12), bg="#fff3e0", width=40, height=3)
lbl_clic.pack(pady=10)

def clic_souris(event):
    lbl_clic.config(text=f"Clic à x={event.x}, y={event.y}")

lbl_clic.bind("<Button-1>", clic_souris)

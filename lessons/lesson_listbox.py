# Leçon : La Listbox
# Une Listbox permet d'afficher une liste de choix sélectionnables.

# Créer une Listbox
listbox = tk.Listbox(root, width=30, height=8, font=("Arial", 12))
listbox.pack(pady=10)

# Ajouter des éléments
fruits = ["Pomme", "Banane", "Cerise", "Fraise", "Mangue", "Orange"]
for fruit in fruits:
    listbox.insert(tk.END, fruit)

# Label pour afficher la sélection
lbl_selection = tk.Label(root, text="Sélection : aucune", font=("Arial", 11))
lbl_selection.pack(pady=5)

# Fonction pour récupérer la sélection
def afficher_selection(event):
    selection = listbox.curselection()
    if selection:
        item = listbox.get(selection[0])
        lbl_selection.config(text=f"Sélection : {item}")

listbox.bind("<<ListboxSelect>>", afficher_selection)

# Bouton pour supprimer la sélection
def supprimer():
    selection = listbox.curselection()
    if selection:
        listbox.delete(selection[0])
        lbl_selection.config(text="Sélection : supprimée")

btn_supprimer = tk.Button(root, text="Supprimer", command=supprimer, bg="#ef5350", fg="white")
btn_supprimer.pack(pady=5)

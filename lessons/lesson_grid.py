# Leçon : Le gestionnaire de placement Grid
# Grid permet d'organiser les widgets dans un tableau (lignes et colonnes).

lbl_nom = tk.Label(root, text="Nom :")
lbl_nom.grid(row=0, column=0, padx=5, pady=5, sticky="e")

ent_nom = tk.Entry(root)
ent_nom.grid(row=0, column=1, padx=5, pady=5)

lbl_prenom = tk.Label(root, text="Prénom :")
lbl_prenom.grid(row=1, column=0, padx=5, pady=5, sticky="e")

ent_prenom = tk.Entry(root)
ent_prenom.grid(row=1, column=1, padx=5, pady=5)

btn_soumettre = tk.Button(root, text="Soumettre")
btn_soumettre.grid(row=2, column=0, columnspan=2, pady=10)

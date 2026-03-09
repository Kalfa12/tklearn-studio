# Leçon : Les Champs de saisie (Entry)
# Un Entry permet à l'utilisateur de saisir une ligne de texte.

lbl = tk.Label(root, text="Entrez votre nom :")
lbl.pack(pady=5)

champ_saisie = tk.Entry(root, width=30)
champ_saisie.pack(pady=5)

def recuperer_texte():
    texte = champ_saisie.get()
    print(f"Vous avez saisi : {texte}")
    
btn_valider = tk.Button(root, text="Valider", command=recuperer_texte)
btn_valider.pack(pady=10)

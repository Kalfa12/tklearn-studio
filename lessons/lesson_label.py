# Leçon : Les Labels
# Un Label permet d'afficher du texte ou une image.

lbl_titre = tk.Label(root, text="Bienvenue dans TkLearn Studio!", font=("Arial", 16, "bold"), fg="blue")
lbl_titre.pack(pady=10)

lbl_info = tk.Label(root, text="Voici un label avec un fond coloré.", bg="yellow", padx=10, pady=5)
lbl_info.pack(pady=5)

lbl_relief = tk.Label(root, text="Label avec bordure (relief)", relief="sunken", bd=2, padx=10, pady=5)
lbl_relief.pack(pady=5)

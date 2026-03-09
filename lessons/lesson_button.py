# Leçon : Les Boutons
# Un Bouton permet de déclencher une action lorsqu'on clique dessus.

def dire_bonjour():
    print("Bonjour de la part du bouton !")

btn_simple = tk.Button(root, text="Cliquez-moi", command=dire_bonjour)
btn_simple.pack(pady=10)

# Un bouton utilisant une fonction anonyme (lambda)
btn_lambda = tk.Button(root, text="Bouton Lambda", command=lambda: print("Action déclenchée via lambda!"), bg="lightgreen")
btn_lambda.pack(pady=10)

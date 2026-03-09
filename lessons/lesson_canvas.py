# Leçon : Le Canvas
# Le Canvas est un widget puissant pour dessiner des formes, lignes, textes et images.

canvas = tk.Canvas(root, width=350, height=300, bg="white")
canvas.pack(pady=10)

# Dessiner un rectangle bleu
canvas.create_rectangle(50, 50, 150, 120, fill="lightblue", outline="blue", width=2)

# Dessiner un cercle rouge
canvas.create_oval(180, 50, 280, 150, fill="red", outline="darkred", width=2)

# Dessiner une ligne verte
canvas.create_line(50, 200, 300, 200, fill="green", width=3)

# Dessiner du texte
canvas.create_text(175, 260, text="Canvas Tkinter !", font=("Arial", 16, "bold"), fill="purple")

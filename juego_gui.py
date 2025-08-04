import tkinter as tk
import random

class JuegoMemoria:
    def __init__(self, root):
        self.root = root
        self.root.title("Juego de Memoria")
        self.root.geometry("480x360")

        self.nivel = 1
        self.secuencia = ""
        self.modo_oscuro = False

        # Temas
        self.temas = {
            "claro": {
                "bg": "#e6f2ff",
                "fg": "#004080",
                "entry_bg": "white",
                "entry_fg": "black",
                "button_bg": "#66b3ff",
                "button_fg": "white",
                "feedback_color_ok": "green",
                "feedback_color_err": "red",
                "hover": "#3399ff"
            },
            "oscuro": {
                "bg": "#1e1e1e",
                "fg": "#ffffff",
                "entry_bg": "#333333",
                "entry_fg": "#ffffff",
                "button_bg": "#444444",
                "button_fg": "white",
                "feedback_color_ok": "#00cc66",
                "feedback_color_err": "#ff6666",
                "hover": "#555555"
            }
        }

        self.tema = self.temas["claro"]
        self.crear_widgets()
        self.aplicar_tema()

    def crear_widgets(self):
        self.label = tk.Label(self.root, font=("Helvetica", 16, "bold"))
        self.label.pack(pady=30)

        self.entry = tk.Entry(self.root, font=("Helvetica", 20), justify='center', width=10)
        self.entry.bind("<Return>", self.validar_enter)

        self.boton = tk.Button(self.root, font=("Helvetica", 14, "bold"),
                               relief="flat", padx=10, pady=5, command=self.iniciar_juego)
        self.boton.pack()

        self.feedback_label = tk.Label(self.root, font=("Helvetica", 14, "bold"))
        self.feedback_label.pack(pady=20)

        # Botón modo oscuro abajo a la derecha
        self.toggle_btn = tk.Button(self.root, text="🌙 Modo Oscuro", command=self.toggle_tema,
                                    font=("Helvetica", 10), relief="flat", cursor="hand2")
        self.toggle_btn.place(relx=1.0, rely=1.0, anchor='se', x=-10, y=-10)
        self.toggle_btn.bind("<Enter>", self.hover_on)
        self.toggle_btn.bind("<Leave>", self.hover_off)

    def aplicar_tema(self):
        self.tema = self.temas["oscuro"] if self.modo_oscuro else self.temas["claro"]

        self.root.configure(bg=self.tema["bg"])
        self.label.config(bg=self.tema["bg"], fg=self.tema["fg"])
        self.entry.config(bg=self.tema["entry_bg"], fg=self.tema["entry_fg"],
                          insertbackground=self.tema["entry_fg"])
        self.feedback_label.config(bg=self.tema["bg"])
        self.boton.config(bg=self.tema["button_bg"], fg=self.tema["button_fg"],
                          activebackground=self.tema["button_bg"])
        self.toggle_btn.config(bg=self.tema["bg"], fg=self.tema["fg"],
                               activebackground=self.tema["hover"], activeforeground=self.tema["fg"])

    def toggle_tema(self):
        self.modo_oscuro = not self.modo_oscuro
        self.toggle_btn.config(text="🌞 Modo Claro" if self.modo_oscuro else "🌙 Modo Oscuro")
        self.aplicar_tema()

    def hover_on(self, event):
        self.toggle_btn.config(bg=self.tema["hover"])

    def hover_off(self, event):
        self.toggle_btn.config(bg=self.tema["bg"])

    def iniciar_juego(self):
        self.boton.pack_forget()
        self.entry.pack_forget()
        self.feedback_label.config(text="", fg=self.tema["fg"])
        self.label.config(text=f"📈 Nivel {self.nivel}")
        self.root.after(1000, self.mostrar_secuencia)

    def mostrar_secuencia(self):
        self.secuencia = ''.join(str(random.randint(0, 9)) for _ in range(self.nivel))
        self.label.config(text=f"🧠 Memoriza: {self.secuencia}")
        self.root.after(1500 + 400 * self.nivel, self.ocultar_secuencia)

    def ocultar_secuencia(self):
        self.label.config(text="✏️ Ingresá la secuencia:")
        self.entry.delete(0, tk.END)
        self.entry.pack(pady=10)
        self.boton.config(text="✅ Validar", command=self.validar)
        self.boton.pack()

    def validar(self):
        intento = self.entry.get()
        if intento == self.secuencia:
            self.nivel += 1
            self.feedback_label.config(text="✔️ ¡Correcto!", fg=self.tema["feedback_color_ok"])
            self.root.after(1200, self.iniciar_juego)
        else:
            self.label.config(text=f"❌ Secuencia incorrecta.\nEra: {self.secuencia}")
            self.feedback_label.config(text=f"Llegaste al nivel {self.nivel}",
                                       fg=self.tema["feedback_color_err"])
            self.entry.pack_forget()
            self.boton.config(text="🔄 Reiniciar", command=self.reiniciar)
            self.boton.pack()

    def validar_enter(self, event):
        if self.boton.cget("text") == "✅ Validar":
            self.validar()

    def reiniciar(self):
        self.nivel = 1
        self.label.config(text="🔁 Juego reiniciado. Presioná para comenzar.")
        self.feedback_label.config(text="")
        self.boton.config(text="🎮 Empezar", command=self.iniciar_juego)
        self.boton.pack()

# Ejecutar
if __name__ == "__main__":
    root = tk.Tk()
    app = JuegoMemoria(root)
    root.mainloop()

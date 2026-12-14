"""
Fase 1 - Aplicación de escritorio con tkinter.
App sencilla de tareas con una identidad visual propia:
paleta azul/pizarra, tipografía clara, espaciados consistentes y estados hover.
"""

import tkinter as tk
from tkinter import font as tkfont

# ---------- Identidad visual ----------

COLORES = {
    "fondo": "#F4F6FB",
    "cabecera": "#1E2A44",
    "panel": "#FFFFFF",
    "acento": "#3B6EF5",
    "acento_hover": "#2A56D0",
    "texto": "#1E2433",
    "texto_suave": "#8A93A8",
    "borde": "#E3E7F0",
    "hecho": "#2BB673",
    "peligro": "#E5534B",
}

FAMILIA = "Segoe UI"
PAD = 18
ESPACIO = 8


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Mis tareas")
        self.geometry("460x640")
        self.minsize(380, 480)
        self.configure(bg=COLORES["fondo"])

        self.tareas = []  # lista de dicts: {"texto": str, "hecha": bool}

        self._fuentes()
        self._construir_cabecera()
        self._construir_entrada()
        self._construir_pie()
        self._construir_lista()
        self._pintar()

        self.entrada.focus_set()

    # ---------- Construcción ----------

    def _fuentes(self):
        self.f_titulo = tkfont.Font(family=FAMILIA, size=20, weight="bold")
        self.f_subtitulo = tkfont.Font(family=FAMILIA, size=10)
        self.f_texto = tkfont.Font(family=FAMILIA, size=11)
        self.f_boton = tkfont.Font(family=FAMILIA, size=10, weight="bold")
        self.f_pequena = tkfont.Font(family=FAMILIA, size=9)

    def _construir_cabecera(self):
        cabecera = tk.Frame(self, bg=COLORES["cabecera"], padx=PAD, pady=20)
        cabecera.pack(fill="x")

        tk.Label(
            cabecera, text="Mis tareas", font=self.f_titulo,
            bg=COLORES["cabecera"], fg="#FFFFFF", anchor="w",
        ).pack(fill="x")

        tk.Label(
            cabecera, text="Organiza tu día, una cosa a la vez",
            font=self.f_subtitulo, bg=COLORES["cabecera"],
            fg="#B8C4DE", anchor="w",
        ).pack(fill="x", pady=(2, 0))

    def _construir_entrada(self):
        fila = tk.Frame(self, bg=COLORES["fondo"], padx=PAD, pady=PAD)
        fila.pack(fill="x")

        self.entrada = tk.Entry(
            fila, font=self.f_texto, relief="flat", bd=0,
            bg=COLORES["panel"], fg=COLORES["texto"],
            insertbackground=COLORES["acento"],
            highlightthickness=2,
            highlightbackground=COLORES["borde"],
            highlightcolor=COLORES["acento"],
        )
        self.entrada.pack(side="left", fill="x", expand=True, ipady=8)
        self.entrada.bind("<Return>", lambda e: self.añadir())

        self.boton_añadir = tk.Button(
            fila, text="Añadir", font=self.f_boton,
            bg=COLORES["acento"], fg="#FFFFFF",
            activebackground=COLORES["acento_hover"],
            activeforeground="#FFFFFF",
            relief="flat", bd=0, padx=18, cursor="hand2",
            command=self.añadir,
        )
        self.boton_añadir.pack(side="left", padx=(ESPACIO, 0), ipady=6)
        self._hover(self.boton_añadir, COLORES["acento"], COLORES["acento_hover"])

    def _construir_pie(self):
        # Se empaqueta antes que la lista para que siempre quede visible abajo
        self.pie = tk.Frame(self, bg=COLORES["fondo"], padx=PAD, pady=PAD)
        self.pie.pack(side="bottom", fill="x")

        self.contador = tk.Label(
            self.pie, font=self.f_pequena,
            bg=COLORES["fondo"], fg=COLORES["texto_suave"],
        )
        self.contador.pack(side="left")

        self.boton_limpiar = tk.Button(
            self.pie, text="Limpiar completadas", font=self.f_pequena,
            bg=COLORES["fondo"], fg=COLORES["acento"],
            activebackground=COLORES["fondo"],
            activeforeground=COLORES["acento_hover"],
            relief="flat", bd=0, cursor="hand2",
            command=self.limpiar_completadas,
        )
        self.boton_limpiar.pack(side="right")

    def _construir_lista(self):
        contenedor = tk.Frame(self, bg=COLORES["fondo"], padx=PAD)
        contenedor.pack(fill="both", expand=True)

        self.lista = tk.Frame(contenedor, bg=COLORES["fondo"])
        self.lista.pack(fill="both", expand=True)

    # ---------- Lógica ----------

    def añadir(self):
        texto = self.entrada.get().strip()
        if not texto:
            return
        self.tareas.append({"texto": texto, "hecha": False})
        self.entrada.delete(0, "end")
        self._pintar()

    def alternar(self, indice):
        self.tareas[indice]["hecha"] = not self.tareas[indice]["hecha"]
        self._pintar()

    def eliminar(self, indice):
        del self.tareas[indice]
        self._pintar()

    def limpiar_completadas(self):
        self.tareas = [t for t in self.tareas if not t["hecha"]]
        self._pintar()

    # ---------- Pintado ----------

    def _pintar(self):
        for widget in self.lista.winfo_children():
            widget.destroy()

        if not self.tareas:
            tk.Label(
                self.lista, text="Todo despejado.\nAñade tu primera tarea arriba.",
                font=self.f_texto, bg=COLORES["fondo"],
                fg=COLORES["texto_suave"], justify="center",
            ).pack(expand=True, pady=40)
        else:
            for i, tarea in enumerate(self.tareas):
                self._fila(i, tarea)

        hechas = sum(1 for t in self.tareas if t["hecha"])
        self.contador.config(text=f"{hechas} de {len(self.tareas)} completadas")
        self.boton_limpiar.pack_forget() if hechas == 0 else self.boton_limpiar.pack(side="right")

    def _fila(self, indice, tarea):
        hecha = tarea["hecha"]

        fila = tk.Frame(
            self.lista, bg=COLORES["panel"], padx=14, pady=12,
            highlightthickness=1, highlightbackground=COLORES["borde"],
        )
        fila.pack(fill="x", pady=4)

        # Círculo de estado
        circulo = tk.Label(
            fila, text="✓" if hecha else " ", width=2,
            font=self.f_boton,
            bg=COLORES["hecho"] if hecha else COLORES["panel"],
            fg="#FFFFFF",
            highlightthickness=2,
            highlightbackground=COLORES["hecho"] if hecha else COLORES["borde"],
            cursor="hand2",
        )
        circulo.pack(side="left", padx=(0, 12))

        # Texto de la tarea
        f_tarea = tkfont.Font(family=FAMILIA, size=11, overstrike=hecha)
        texto = tk.Label(
            fila, text=tarea["texto"], font=f_tarea, anchor="w",
            bg=COLORES["panel"],
            fg=COLORES["texto_suave"] if hecha else COLORES["texto"],
            wraplength=300, justify="left", cursor="hand2",
        )
        texto.pack(side="left", fill="x", expand=True)

        # Botón eliminar
        borrar = tk.Label(
            fila, text="✕", font=self.f_boton,
            bg=COLORES["panel"], fg=COLORES["texto_suave"], cursor="hand2",
        )
        borrar.pack(side="right", padx=(8, 0))

        # Interacciones
        for w in (circulo, texto):
            w.bind("<Button-1>", lambda e, i=indice: self.alternar(i))
        borrar.bind("<Button-1>", lambda e, i=indice: self.eliminar(i))
        borrar.bind("<Enter>", lambda e: borrar.config(fg=COLORES["peligro"]))
        borrar.bind("<Leave>", lambda e: borrar.config(fg=COLORES["texto_suave"]))

    # ---------- Utilidades ----------

    @staticmethod
    def _hover(boton, normal, encima):
        boton.bind("<Enter>", lambda e: boton.config(bg=encima))
        boton.bind("<Leave>", lambda e: boton.config(bg=normal))


if __name__ == "__main__":
    App().mainloop()

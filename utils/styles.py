# Importamos Tkinter y ttk (temas y estilos avanzados)
import tkinter as tk
from tkinter import ttk

# ==== COLORES Y FUENTES GLOBALES ====
PRIMARY_COLOR = "#2980b9"     # Azul principal
SUCCESS_COLOR = "#2ecc71"     # Verde (éxito)
DANGER_COLOR = "#e74c3c"      # Rojo (peligro / eliminar)
WARNING_COLOR = "#f39c12"     # Naranja (advertencia)
INFO_COLOR = "#8e44ad"        # Morado (informativo)
TEXT_COLOR = "#ffffff"        # Blanco (texto en botones/headers)

# Fuente estándar
FONT = ("Segoe UI", 10)
# Fuente en negrita
FONT_BOLD = ("Segoe UI", 10, "bold")


# ==== ESTILOS GLOBALES PARA TREEVIEW (tablas) ====
def apply_global_style(tree_widget=None):
    style = ttk.Style()              # Objeto de estilos
    style.theme_use('default')       # Usamos tema base por defecto

    # Configuración general para las filas de la tabla
    style.configure("Treeview",
        background="#f4f4f4",        # Fondo gris claro
        foreground="black",          # Texto negro
        rowheight=28,                # Altura de cada fila
        fieldbackground="#f4f4f4",   # Fondo de campo
        font=FONT                    # Fuente estándar
    )

    # Estilo cuando una fila es seleccionada
    style.map("Treeview", background=[('selected', PRIMARY_COLOR)])

    # Configuración para los encabezados de la tabla
    style.configure("Treeview.Heading",
        font=FONT_BOLD,              # Negrita
        background="#2c3e50",        # Fondo gris oscuro
        foreground=TEXT_COLOR        # Texto blanco
    )

    # Estilos de filas alternadas (efecto zebra)
    if tree_widget:
        tree_widget.tag_configure('evenrow', background="#ecf0f1")  # Gris muy claro
        tree_widget.tag_configure('oddrow', background="#ffffff")   # Blanco


# ==== BOTÓN PERSONALIZADO ====
def styled_button(master, text, command, bg=PRIMARY_COLOR):
    return tk.Button(
        master,
        text=text,                   # Texto del botón
        font=FONT_BOLD,              # Fuente en negrita
        bg=bg,                       # Color de fondo (por defecto azul primario)
        fg=TEXT_COLOR,               # Texto blanco
        activebackground="#1c5980",  # Color al hacer clic
        relief="flat",               # Sin relieve (estilo plano)
        bd=0,                        # Sin borde
        padx=10,                     # Espaciado interno (horizontal)
        pady=5,                      # Espaciado interno (vertical)
        command=command              # Función a ejecutar al hacer clic
    )

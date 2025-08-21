# Importamos Tkinter para la interfaz gráfica
import tkinter as tk


# ==== CLASE SIDEBAR ====
class Sidebar(tk.Frame):
    def __init__(self, parent, switch_callback):
        # Inicializamos un Frame con fondo azul oscuro y ancho fijo
        super().__init__(parent, bg="#2c3e50", width=200)

        # Guardamos el callback que permitirá cambiar de vista al hacer clic en un botón
        self.switch_callback = switch_callback

        # Creamos los botones de navegación
        self.create_buttons()

    # ==== CREAR BOTONES DE MENÚ ====
    def create_buttons(self):
        # Opciones del menú lateral
        opciones = ["Dashboard", "Auto Memory Dolls", "Clientes", "Cartas"]

        # Recorremos las opciones y creamos un botón para cada una
        for opcion in opciones:
            btn = tk.Button(
                self,                         # Padre (el Sidebar mismo)
                text=opcion,                  # Texto del botón
                fg="white",                   # Texto blanco
                bg="#34495e",                 # Fondo gris azulado
                font=("Arial", 12),           # Fuente
                relief="flat",                # Estilo plano (sin bordes 3D)
                padx=10,                      # Margen interno horizontal
                pady=10,                      # Margen interno vertical
                # Al hacer clic se ejecuta el callback pasando la opción seleccionada
                command=lambda opt=opcion: self.switch_callback(opt)
            )
            # Empaquetamos el botón en el Sidebar, expandiendo a lo ancho
            btn.pack(fill="x", pady=5, padx=10)


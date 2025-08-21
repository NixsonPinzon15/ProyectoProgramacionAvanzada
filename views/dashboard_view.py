# Importamos Tkinter (interfaz gráfica)
import tkinter as tk
# Importamos ttk (widgets avanzados)
from tkinter import ttk
# Importamos la conexión a la base de datos
from config.database import get_connection


# Vista del Dashboard
class DashboardView(tk.Frame):
    def __init__(self, parent):
        # Inicializamos el Frame con fondo blanco
        super().__init__(parent, bg="white")
        self.parent = parent
        # Creamos los widgets del dashboard
        self.create_widgets()

    # ==== CREAR INTERFAZ ====
    def create_widgets(self):
        # Título principal
        tk.Label(self, text="Dashboard", font=("Arial", 20, "bold"), bg="white").pack(pady=20)

        # Contenedor donde se ubicarán las tarjetas (widgets de resumen)
        container = tk.Frame(self, bg="white")
        container.pack(pady=10)

        # === Consultas a la base de datos ===
        total_dolls = self.get_count("SELECT COUNT(*) FROM dolls")                     # Total de Dolls registradas
        active_dolls = self.get_count("SELECT COUNT(*) FROM dolls WHERE estado = 'activo'")  # Dolls activas
        total_clients = self.get_count("SELECT COUNT(*) FROM clients")                # Total de clientes
        total_letters = self.get_count("SELECT COUNT(*) FROM letters")                # Total de cartas

        # === Tarjetas resumen ===
        self.create_widget(container, "Total Dolls", total_dolls, "#2980b9")       # Azul
        self.create_widget(container, "Dolls Activas", active_dolls, "#27ae60")    # Verde
        self.create_widget(container, "Clientes", total_clients, "#f39c12")        # Amarillo
        self.create_widget(container, "Cartas", total_letters, "#8e44ad")          # Morado

    # ==== CREAR TARJETA ====
    def create_widget(self, parent, title, value, color):
        # Frame que representa una tarjeta con color de fondo
        frame = tk.Frame(parent, bg=color, width=200, height=100)
        frame.pack_propagate(False)   # Evita que se ajuste al contenido
        frame.pack(side="left", padx=10)

        # Título de la tarjeta
        tk.Label(frame, text=title, font=("Arial", 12, "bold"), bg=color, fg="white").pack()
        # Valor numérico
        tk.Label(frame, text=str(value), font=("Arial", 24, "bold"), bg=color, fg="white").pack()

    # ==== CONSULTA A LA BD (helper) ====
    def get_count(self, query):
        # Abre conexión
        conn = get_connection()
        cursor = conn.cursor()
        # Ejecuta consulta
        cursor.execute(query)
        # Obtiene el primer valor (COUNT)
        result = cursor.fetchone()[0]
        # Cierra conexión
        conn.close()
        return result



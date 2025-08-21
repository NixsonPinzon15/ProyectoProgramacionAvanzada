# Importamos la librería principal de interfaces gráficas Tkinter
import tkinter as tk

# Importamos la clase Sidebar (barra lateral) desde la carpeta components
from components.sidebar import Sidebar

# Importamos la función que inicializa la base de datos
from config.database import setup_database


# Definimos la clase principal de la aplicación
class PostalCHApp:
    def __init__(self, root):  
        # root es la ventana principal de Tkinter
        self.root = root  

        # Establecemos el título de la ventana
        self.root.title("Compañía Postal CH")

        # Definimos el tamaño de la ventana (ancho x alto)
        self.root.geometry("1100x650")

        # Fondo blanco para toda la ventana
        self.root.configure(bg="white")

        # === SIDEBAR ===
        # Creamos la barra lateral, pasándole root y la función switch_view como callback
        self.sidebar = Sidebar(self.root, self.switch_view)

        # Colocamos la sidebar a la izquierda y que ocupe todo el alto
        self.sidebar.pack(side="left", fill="y")

        # === CONTENEDOR PRINCIPAL ===
        # Frame principal que contendrá las diferentes vistas
        self.main_frame = tk.Frame(self.root, bg="white")

        # Lo ubicamos a la derecha y que ocupe todo el espacio restante
        self.main_frame.pack(side="right", fill="both", expand=True)

        # Variable que guarda la vista actual para poder destruirla al cambiar
        self.current_view = None

        # Al iniciar la app, cargamos la vista Dashboard por defecto
        self.switch_view("Dashboard")


    # Función que cambia de vista según el nombre recibido
    def switch_view(self, view_name):
        # Si ya existe una vista cargada, la destruimos
        if self.current_view:
            self.current_view.destroy()

        # Dependiendo del nombre de la vista, importamos y creamos la clase correspondiente
        if view_name == "Dashboard":
            from views.dashboard_view import DashboardView
            self.current_view = DashboardView(self.main_frame)

        elif view_name == "Auto Memory Dolls":
            from views.dolls_view import DollsView
            self.current_view = DollsView(self.main_frame)

        elif view_name == "Clientes":
            from views.clients_view import ClientsView
            self.current_view = ClientsView(self.main_frame)

        elif view_name == "Cartas":
            from views.letters_view import LettersView
            self.current_view = LettersView(self.main_frame)

        # Empaquetamos la vista nueva dentro del main_frame
        self.current_view.pack(fill="both", expand=True)


# === PUNTO DE ENTRADA DE LA APP ===
if __name__ == "__main__":
    # Llamamos a setup_database() para crear la base de datos si no existe
    from config.database import setup_database
    setup_database()  

    # Creamos la ventana principal de Tkinter
    root = tk.Tk()

    # Inicializamos nuestra app con la ventana root
    app = PostalCHApp(root)

    # Iniciamos el loop principal de la interfaz gráfica
    root.mainloop()


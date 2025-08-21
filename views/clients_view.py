# Importamos Tkinter
import tkinter as tk
# Widgets avanzados y utilidades (combobox, alertas, etc.)
from tkinter import ttk, messagebox
# Estilos personalizados y helpers para botones
from utils.styles import apply_global_style, styled_button, SUCCESS_COLOR, DANGER_COLOR, INFO_COLOR
# Funciones del controlador de clientes (CRUD)
from controllers.clients_controller import get_all_clients, insert_client, get_client_by_id, update_client, delete_client
# Validaciones de datos
from utils.validators import validar_cliente


# Vista de Clientes (pantalla CRUD)
class ClientsView(tk.Frame):
    def __init__(self, parent):
        # Inicializamos el frame con fondo blanco
        super().__init__(parent, bg="white") 
        #Este código está dentro del constructor de una clase hija (subclase) y lo que hace es inicializar la clase padre con los parámetros parent (contenedor) y bg="white" (fondo blanco). Es una forma de trabajar con herencia en Python, especialmente como Tkinter.
        
        # Construimos la interfaz
        self.create_widgets() 
        #En esta instancia, ejecuta el método create_widgets que se encarga de crear los elementos gráficos (widgets)
        
        # Cargamos datos al iniciar
        self.load_data() 
        #Ejecuta el método load_data para preparar o traer los datos que usará esta instancia”. Sirve para separar claramente la carga de datos de la construcción de la interfaz.

    # ==== CREAR INTERFAZ ====
    def create_widgets(self): # def create_widgets(self): define un método dentro de la clase. Su función es construir la interfaz gráfica de la ventana.El parámetro self permite guardar los widgets como atributos de la clase para usarlos después.
        # Estilos globales
        apply_global_style()
        # Título
        tk.Label(self, text="Clientes", font=("Segoe UI", 18, "bold"), bg="white").pack(pady=10) 
        #Crea una Label (etiqueta) dentro del contenedor self. Texto: "Clientes". Fuente: familia Segoe UI, tamaño 18, estilo negrita. Fondo blanco. Empaqueta (pack) la etiqueta con un margen vertical de 10 píxeles.

        # Botón para agregar nuevo cliente
        styled_button(self, "➕ Nuevo Registro", self.open_new_modal, SUCCESS_COLOR).pack(pady=5)

        # --- FILTROS ---
        filtro_frame = tk.Frame(self, bg="white")
        filtro_frame.pack(pady=5) 
        #Crea un Frame contenedor para los filtros (fondo blanco). Lo empaqueta con margen vertical de 5.

        # Filtro por nombre
        tk.Label(filtro_frame, text="Buscar por nombre:", bg="white").pack(side="left", padx=5)
        self.entry_busqueda = tk.Entry(filtro_frame, width=20)
        self.entry_busqueda.pack(side="left", padx=5) 
        #Etiqueta “Buscar por nombre:” dentro del filtro_frame.
        #Usa pack(side="left") para ubicarla a la izquierda y padx=5 para margen horizontal.
        #Crea un Entry (campo de texto) para escribir el nombre a buscar, 20 caracteres de ancho.
        #Lo empaqueta a la izquierda con margen horizontal.

        # Filtro por ciudad
        tk.Label(filtro_frame, text="Ciudad:", bg="white").pack(side="left")
        self.combo_ciudad = ttk.Combobox(filtro_frame, state="readonly", width=15)
        self.combo_ciudad.pack(side="left", padx=5)
        #Etiqueta “Ciudad:” en el frame de filtros.
        #Combobox de ttk (estilo nativo), state="readonly" para obligar a elegir una opción de la lista.
        #Ancho 15, empaquetado a la izquierda con margen horizontal.

        # Botón buscar
        styled_button(filtro_frame, "🔍 Buscar", self.load_data).pack(side="left", padx=5)
        #Botón estilizado “🔍 Buscar”.
        #Acción: self.load_data (recargará los datos aplicando filtros).
        #Se coloca a la izquierda con margen horizontal.

        # --- TABLA PRINCIPAL ---
        columns = ("nombre", "ciudad", "motivo", "contacto")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=10)

        # Encabezados de la tabla
        for col in columns:
            self.tree.heading(col, text=col.capitalize())

        # Mostrar tabla
        self.tree.pack(pady=10, fill="both", expand=True)

        # Acción doble clic -> opciones
        self.tree.bind("<Double-1>", self.on_double_click)

        # Estilos de zebra y temas
        apply_global_style(self.tree)

    # ==== CARGAR DATOS ====
    def load_data(self):
        # Limpiar tabla antes de recargar
        for row in self.tree.get_children():
            self.tree.delete(row)

        # Obtener valores de filtros
        nombre_filtro = self.entry_busqueda.get().lower().strip() if hasattr(self, 'entry_busqueda') else ""
        ciudad_filtro = self.combo_ciudad.get() if hasattr(self, 'combo_ciudad') else ""

        # Consultamos todos los clientes
        rows = get_all_clients()

        # Cargar lista de ciudades en el combo (solo 1ra vez)
        if not hasattr(self, 'ciudades_cargadas'):
            ciudades = sorted(set([r[2] for r in rows]))
            self.combo_ciudad['values'] = [""] + ciudades
            self.ciudades_cargadas = True

        # Filtramos resultados
        filtered_rows = []
        for row in rows:
            nombre_ok = nombre_filtro in row[1].lower()
            ciudad_ok = ciudad_filtro == "" or ciudad_filtro == row[2]
            if nombre_ok and ciudad_ok:
                filtered_rows.append(row)

        # Insertamos en tabla
        for row in filtered_rows:
            self.tree.insert("", "end", iid=row[0], values=row[1:])

    # ==== CREAR NUEVO CLIENTE ====
    def open_new_modal(self):
        modal = tk.Toplevel(self)
        modal.title("Nuevo Cliente")
        modal.geometry("400x400")
        modal.transient(self)
        modal.grab_set()
        modal.configure(bg="white")

        # Campos de formulario
        campos = ["Nombre", "Ciudad", "Motivo", "Contacto"]
        entradas = {}

        for campo in campos:
            tk.Label(modal, text=campo+":", bg="white").pack(pady=5)
            entry = tk.Entry(modal)
            entry.pack()
            entradas[campo.lower()] = entry

        # Acción guardar
        def guardar():
            nombre = entradas["nombre"].get()
            ciudad = entradas["ciudad"].get()
            motivo = entradas["motivo"].get()
            contacto = entradas["contacto"].get()

            # Validar datos
            valido, error = validar_cliente(nombre, ciudad, motivo, contacto)
            if not valido:
                messagebox.showerror("Error", error)
                return

            # Insertar en BD
            insert_client(nombre, ciudad, motivo, contacto)
            modal.destroy()
            self.load_data()

        styled_button(modal, "Guardar", guardar, SUCCESS_COLOR).pack(pady=10)

    # ==== OPCIONES (doble clic en tabla) ====
    def on_double_click(self, event):
        item = self.tree.selection()
        if item:
            client_id = item[0]
            opciones = tk.Toplevel(self)
            opciones.title("Acciones")
            opciones.geometry("200x180")
            opciones.transient(self)
            opciones.grab_set()

            # Acciones disponibles
            styled_button(opciones, "✏️ Editar", lambda: [opciones.destroy(), self.edit_client(client_id)]).pack(pady=5)
            styled_button(opciones, "🗑️ Eliminar", lambda: [opciones.destroy(), self.delete_client(client_id)], DANGER_COLOR).pack(pady=5)

    # ==== EDITAR CLIENTE ====
    def edit_client(self, client_id):
        # Obtenemos datos del cliente
        data = get_client_by_id(client_id)

        modal = tk.Toplevel(self)
        modal.title("Editar Cliente")
        modal.geometry("400x400")
        modal.transient(self)
        modal.grab_set()
        modal.configure(bg="white")

        campos = ["Nombre", "Ciudad", "Motivo", "Contacto"]
        entradas = {}

        # Creamos campos prellenados con datos actuales
        for i, campo in enumerate(campos):
            tk.Label(modal, text=campo+":", bg="white").pack(pady=5)
            entry = tk.Entry(modal)
            entry.insert(0, data[i])
            entry.pack()
            entradas[campo.lower()] = entry

        # Acción actualizar
        def actualizar():
            nombre = entradas["nombre"].get()
            ciudad = entradas["ciudad"].get()
            motivo = entradas["motivo"].get()
            contacto = entradas["contacto"].get()

            # Validar datos
            valido, error = validar_cliente(nombre, ciudad, motivo, contacto)
            if not valido:
                messagebox.showerror("Error", error)
                return

            # Guardar cambios en BD
            update_client(client_id, nombre, ciudad, motivo, contacto)
            modal.destroy()
            self.load_data()

        styled_button(modal, "Actualizar", actualizar, INFO_COLOR).pack(pady=10)

    # ==== ELIMINAR CLIENTE ====
    def delete_client(self, client_id):
        # Confirmación antes de eliminar
        confirm = messagebox.askyesno("Confirmar", "¿Eliminar este cliente?")
        if confirm:
            delete_client(client_id)
            self.load_data()

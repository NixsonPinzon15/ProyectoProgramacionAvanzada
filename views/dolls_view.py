# Importamos la librería base Tkinter
import tkinter as tk
# Importamos widgets avanzados y utilidades
from tkinter import ttk, messagebox

# Importamos las funciones del controlador (CRUD de Dolls)
from controllers.dolls_controller import (
    get_all_dolls,   # Obtener todas las Dolls
    get_doll_by_id,  # Obtener una Doll por su ID
    insert_doll,     # Insertar nueva Doll
    update_doll,     # Actualizar Doll existente
    delete_doll      # Eliminar Doll
)

# Validaciones de datos
from utils.validators import validar_doll
# Estilos y helpers visuales
from utils.styles import apply_global_style, styled_button, SUCCESS_COLOR, DANGER_COLOR, INFO_COLOR


# Vista de Dolls (pantalla CRUD)
class DollsView(tk.Frame):
    def __init__(self, parent):
        # Inicializamos el Frame principal con fondo blanco
        super().__init__(parent, bg="white")
        self.parent = parent
        # Construcción de la interfaz
        self.create_widgets()
        # Cargar datos al iniciar
        self.load_data()

    # ==== CREAR INTERFAZ ====
    def create_widgets(self):
        # Aplicamos estilos globales
        apply_global_style()

        # Título principal
        tk.Label(self, text="Auto Memory Dolls", font=("Segoe UI", 18, "bold"), bg="white").pack(pady=10)

        # Botón para crear nueva Doll
        styled_button(self, "➕ Nueva Doll", self.open_new_modal, SUCCESS_COLOR).pack(pady=5)

        # --- Filtros: búsqueda por nombre + estado ---
        filtro_frame = tk.Frame(self, bg="white")
        filtro_frame.pack(pady=5)

        # Filtro nombre
        tk.Label(filtro_frame, text="Buscar por nombre:", bg="white").pack(side="left", padx=5)
        self.entry_busqueda = tk.Entry(filtro_frame, width=20)
        self.entry_busqueda.pack(side="left", padx=5)

        # Filtro estado
        tk.Label(filtro_frame, text="Estado:", bg="white").pack(side="left")
        self.combo_estado = ttk.Combobox(filtro_frame, state="readonly", width=15)
        self.combo_estado["values"] = ["", "activo", "inactivo"]
        self.combo_estado.pack(side="left", padx=5)

        # Botón buscar
        styled_button(filtro_frame, "🔍 Buscar", self.load_data).pack(side="left", padx=5)

        # --- TABLA DE LISTADO ---
        columns = ("nombre", "edad", "estado", "cartas")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=10)

        # Definimos encabezados
        for col in columns:
            self.tree.heading(col, text=col.capitalize())

        # Definimos ancho y alineación de columnas
        self.tree.column("nombre", width=160)
        self.tree.column("edad", width=80, anchor="center")
        self.tree.column("estado", width=110, anchor="center")
        self.tree.column("cartas", width=130, anchor="center")

        # Mostramos la tabla
        self.tree.pack(pady=10, fill="both", expand=True)

        # Scrollbar vertical
        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        # Doble clic sobre fila -> menú de acciones
        self.tree.bind("<Double-1>", self.on_double_click)

        # Aplicamos zebra style en la tabla
        apply_global_style(self.tree)

    # ==== CARGAR DATOS ====
    def load_data(self):
        # Limpiar tabla antes de recargar
        for row in self.tree.get_children():
            self.tree.delete(row)

        # Tomar filtros si existen
        nombre_filtro = self.entry_busqueda.get().lower().strip() if hasattr(self, "entry_busqueda") else ""
        estado_filtro = self.combo_estado.get() if hasattr(self, "combo_estado") else ""

        # Consultamos todas las Dolls desde BD
        rows = get_all_dolls()  # (id, nombre, edad, estado, cartas_escritas)

        filtered_rows = []
        for r in rows:
            nombre_ok = nombre_filtro in r[1].lower()
            estado_ok = (estado_filtro == "") or (estado_filtro == r[3])
            if nombre_ok and estado_ok:
                filtered_rows.append(r)

        # Insertamos filas con zebra style
        for i, row in enumerate(filtered_rows):
            tag = "evenrow" if i % 2 == 0 else "oddrow"
            self.tree.insert("", "end", iid=row[0], values=row[1:], tags=(tag,))

    # ==== CREAR NUEVA DOLL ====
    def open_new_modal(self):
        # Ventana emergente
        modal = tk.Toplevel(self)
        modal.title("Registrar Nueva Doll")
        modal.geometry("320x320")
        modal.transient(self)
        modal.grab_set()
        modal.configure(bg="white")

        # Campos de entrada
        tk.Label(modal, text="Nombre:", bg="white").pack(pady=5)
        entry_nombre = tk.Entry(modal)
        entry_nombre.pack()

        tk.Label(modal, text="Edad:", bg="white").pack(pady=5)
        entry_edad = tk.Entry(modal)
        entry_edad.pack()

        tk.Label(modal, text="Estado (activo/inactivo):", bg="white").pack(pady=5)
        entry_estado = tk.Entry(modal)
        entry_estado.pack()

        tk.Label(modal, text="Cartas escritas:", bg="white").pack(pady=5)
        entry_cartas = tk.Entry(modal)
        entry_cartas.pack()

        # Acción de guardar Doll
        def guardar():
            nombre = entry_nombre.get().strip()
            edad = entry_edad.get().strip()
            estado = entry_estado.get().strip().lower()
            cartas = entry_cartas.get().strip()

            # Validar datos
            valido, error = validar_doll(nombre, edad, estado, cartas)
            if not valido:
                messagebox.showerror("Error", error)
                return

            # Insertar en BD
            insert_doll(nombre, int(edad), estado, int(cartas))
            modal.destroy()
            self.load_data()

        # Botón guardar
        styled_button(modal, "Guardar", guardar, SUCCESS_COLOR).pack(pady=12)

    # ==== OPCIONES (doble clic en tabla) ====
    def on_double_click(self, event):
        item = self.tree.selection()
        if item:
            doll_id = item[0]

            # Ventana emergente con acciones
            opciones = tk.Toplevel(self)
            opciones.title("Acciones")
            opciones.geometry("210x180")
            opciones.transient(self)
            opciones.grab_set()
            opciones.configure(bg="white")

            styled_button(opciones, "👁️ Ver", lambda: [opciones.destroy(), self.view_doll(doll_id)]).pack(pady=6)
            styled_button(opciones, "📝 Editar", lambda: [opciones.destroy(), self.open_edit_modal(doll_id)]).pack(pady=6)
            styled_button(opciones, "🗑️ Eliminar", lambda: [opciones.destroy(), self.confirm_delete_doll(doll_id)], DANGER_COLOR).pack(pady=6)

    # ==== VER DOLL ====
    def view_doll(self, doll_id):
        # Obtenemos datos de la Doll
        doll = get_doll_by_id(doll_id)

        modal = tk.Toplevel(self)
        modal.title("Detalles de la Doll")
        modal.geometry("320x250")
        modal.transient(self)
        modal.grab_set()
        modal.configure(bg="white")

        # Mostramos información
        info = f"""
Nombre: {doll[0]}
Edad: {doll[1]}
Estado: {doll[2]}
Cartas escritas: {doll[3]}
        """

        tk.Label(modal, text=info.strip(), font=("Segoe UI", 12), justify="left", bg="white").pack(pady=20)
        styled_button(modal, "Cerrar", modal.destroy).pack(pady=10)

    # ==== EDITAR DOLL ====
    def open_edit_modal(self, doll_id):
        # Cargar datos actuales
        doll = get_doll_by_id(doll_id)

        modal = tk.Toplevel(self)
        modal.title("Editar Doll")
        modal.geometry("320x320")
        modal.transient(self)
        modal.grab_set()
        modal.configure(bg="white")

        # Campos de edición (con valores actuales)
        tk.Label(modal, text="Nombre:", bg="white").pack(pady=5)
        entry_nombre = tk.Entry(modal)
        entry_nombre.insert(0, doll[0])
        entry_nombre.pack()

        tk.Label(modal, text="Edad:", bg="white").pack(pady=5)
        entry_edad = tk.Entry(modal)
        entry_edad.insert(0, str(doll[1]))
        entry_edad.pack()

        tk.Label(modal, text="Estado:", bg="white").pack(pady=5)
        entry_estado = tk.Entry(modal)
        entry_estado.insert(0, doll[2])
        entry_estado.pack()

        tk.Label(modal, text="Cartas escritas:", bg="white").pack(pady=5)
        entry_cartas = tk.Entry(modal)
        entry_cartas.insert(0, str(doll[3]))
        entry_cartas.pack()

        # Acción de actualizar Doll
        def actualizar():
            nombre = entry_nombre.get().strip()
            edad = entry_edad.get().strip()
            estado = entry_estado.get().strip().lower()
            cartas = entry_cartas.get().strip()

            # Validar
            valido, error = validar_doll(nombre, edad, estado, cartas)
            if not valido:
                messagebox.showerror("Error", error)
                return

            # Guardar cambios
            update_doll(doll_id, nombre, int(edad), estado, int(cartas))
            modal.destroy()
            self.load_data()

        styled_button(modal, "Actualizar", actualizar, INFO_COLOR).pack(pady=12)

    # ==== ELIMINAR DOLL ====
    def confirm_delete_doll(self, doll_id):
        # Confirmación antes de borrar
        confirm = messagebox.askyesno("Confirmar", "¿Eliminar esta Doll?")
        if confirm:
            delete_doll(doll_id)
            self.load_data()

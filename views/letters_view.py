# Importamos la librería base de Tkinter
import tkinter as tk
# Importamos widgets avanzados y utilidades de Tkinter
from tkinter import ttk, messagebox

# Importamos estilos y botones personalizados
from utils.styles import apply_global_style, styled_button, SUCCESS_COLOR, DANGER_COLOR, INFO_COLOR

# Importamos funciones del controlador de Cartas (CRUD y reportes)
from controllers.letters_controller import (
    get_all_letters,       # Listar todas las cartas con filtros
    get_clientes,          # Obtener lista de clientes
    get_dolls_disponibles, # Obtener Dolls disponibles
    insert_letter,         # Insertar nueva carta
    get_letter_by_id,      # Obtener detalle de una carta
    get_letter_edit,       # Obtener contenido editable de carta
    update_letter_content, # Actualizar contenido de carta
    get_letter_estado,     # Obtener estado actual de una carta
    update_letter_estado,  # Cambiar estado de una carta
    delete_letter,         # Eliminar carta
    get_doll_report        # Generar reporte por Doll
)

# Importamos validaciones
from utils.validators import validar_carta

# Librería para manejar fechas
from datetime import datetime


# Vista de Cartas: hereda de Frame de Tkinter
class LettersView(tk.Frame):
    def __init__(self, parent):
        # Inicializamos el frame con fondo blanco
        super().__init__(parent, bg="white")
        # Creamos los widgets de la vista
        self.create_widgets()
        # Cargamos los datos al iniciar
        self.load_data()

    # Método auxiliar: crea un label con estilo uniforme
    def styled_label(self, parent, text):
        return tk.Label(parent, text=text, bg="white", font=("Segoe UI", 10))

    # ==== CREACIÓN DE INTERFAZ ====
    def create_widgets(self):
        # Aplicamos estilos globales (colores, fuentes, etc.)
        apply_global_style()

        # Título de la vista
        tk.Label(self, text="Cartas", font=("Segoe UI", 18, "bold"), bg="white").pack(pady=10)

        # Botón para crear nueva carta
        styled_button(self, "➕ Nueva Carta", self.open_new_modal, SUCCESS_COLOR).pack(pady=5)

        # ==== FILTROS ====
        filtro_frame = tk.Frame(self, bg="white")
        filtro_frame.pack(pady=5)

        # Filtro por cliente (entrada de texto)
        self.styled_label(filtro_frame, "Filtrar por cliente:").pack(side="left")
        self.filtro_cliente = tk.Entry(filtro_frame, width=20)
        self.filtro_cliente.pack(side="left", padx=5)

        # Filtro por estado (combobox con opciones)
        self.styled_label(filtro_frame, "Estado:").pack(side="left")
        self.filtro_estado = ttk.Combobox(filtro_frame, state="readonly", width=15)
        self.filtro_estado['values'] = ["", "borrador", "revisado", "enviado", "archivado"]
        self.filtro_estado.pack(side="left", padx=5)

        # Botón para aplicar filtros
        styled_button(filtro_frame, "🔍 Buscar", self.load_data).pack(side="left", padx=5)

        # ==== TABLA PRINCIPAL ====
        columns = ("cliente", "doll", "fecha", "estado", "contenido")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=10)

        # Encabezados de tabla
        for col in columns:
            self.tree.heading(col, text=col.capitalize())

        self.tree.pack(pady=10, fill="both", expand=True)

        # Acción al hacer doble clic en una fila (abrir menú de opciones)
        self.tree.bind("<Double-1>", self.on_double_click)

        # Aplicamos estilos personalizados a la tabla
        apply_global_style(self.tree)

        # Botón para ver reporte por Doll
        styled_button(self, "📊 Reporte por Doll", self.ver_reporte_dolls, INFO_COLOR).pack(pady=10)

    # ==== CARGAR DATOS EN LA TABLA ====
    def load_data(self):
        # Limpiamos la tabla antes de recargar
        for row in self.tree.get_children():
            self.tree.delete(row)

        # Obtenemos valores de filtros
        cliente_filtro = self.filtro_cliente.get().lower().strip()
        estado_filtro = self.filtro_estado.get()

        # Consultamos cartas filtradas
        rows = get_all_letters(cliente_filtro, estado_filtro)

        # Insertamos resultados en la tabla
        for row in rows:
            self.tree.insert("", "end", iid=row[0], values=row[1:])

    # ==== NUEVA CARTA ====
    def open_new_modal(self):
        # Ventana emergente para nueva carta
        modal = tk.Toplevel(self)
        modal.title("Nueva Carta")
        modal.geometry("400x400")
        modal.transient(self)
        modal.grab_set()
        modal.configure(bg="white")

        # Campo Cliente
        tk.Label(modal, text="Cliente:", bg="white").pack(pady=5)
        combo_cliente = ttk.Combobox(modal, state="readonly")
        combo_cliente.pack()
        clientes = get_clientes()
        combo_cliente['values'] = [f"{c[0]} - {c[1]}" for c in clientes]

        # Campo Doll
        tk.Label(modal, text="Doll asignada:", bg="white").pack(pady=5)
        combo_doll = ttk.Combobox(modal, state="readonly")
        combo_doll.pack()
        dolls = get_dolls_disponibles()
        combo_doll['values'] = [f"{d[0]} - {d[1]}" for d in dolls]
        if dolls:
            combo_doll.current(0)  # Selecciona la primera por defecto

        # Campo Contenido
        tk.Label(modal, text="Contenido (resumen):", bg="white").pack(pady=5)
        txt_contenido = tk.Text(modal, height=6, width=40)
        txt_contenido.pack()

        # Función interna para guardar carta
        def guardar():
            if not combo_cliente.get() or not combo_doll.get():
                messagebox.showerror("Error", "Selecciona cliente y Doll.")
                return

            contenido = txt_contenido.get("1.0", "end").strip()
            cliente_id = int(combo_cliente.get().split(" - ")[0])
            doll_id = int(combo_doll.get().split(" - ")[0])

            # Validación
            valido, error = validar_carta(cliente_id, doll_id, contenido)
            if not valido:
                messagebox.showerror("Error", error)
                return

            # Insertar en BD
            insert_letter(cliente_id, doll_id, contenido)
            modal.destroy()
            self.load_data()

        # Botón guardar
        styled_button(modal, "Guardar", guardar, SUCCESS_COLOR).pack(pady=10)

    # ==== OPCIONES AL HACER DOBLE CLIC ====
    def on_double_click(self, event):
        item = self.tree.selection()
        if item:
            carta_id = item[0]
            opciones = tk.Toplevel(self)
            opciones.title("Acciones")
            opciones.geometry("200x220")
            opciones.transient(self)
            opciones.grab_set()

            # Botones de acción
            styled_button(opciones, "👁️ Ver", lambda: [opciones.destroy(), self.view_letter(carta_id)]).pack(pady=5)
            styled_button(opciones, "✏️ Editar", lambda: [opciones.destroy(), self.edit_letter(carta_id)]).pack(pady=5)
            styled_button(opciones, "➡️ Cambiar Estado", lambda: [opciones.destroy(), self.change_estado(carta_id)]).pack(pady=5)
            styled_button(opciones, "🗑️ Eliminar", lambda: [opciones.destroy(), self.delete_letter(carta_id)], DANGER_COLOR).pack(pady=5)

    # ==== VER CARTA ====
    def view_letter(self, carta_id):
        carta = get_letter_by_id(carta_id)

        modal = tk.Toplevel(self)
        modal.title("Detalle de la Carta")
        modal.geometry("400x350")
        modal.transient(self)
        modal.grab_set()
        modal.configure(bg="white")

        # Texto con la información
        info = f"""
Cliente: {carta[0]}
Doll asignada: {carta[1]}
Fecha: {carta[2]}
Estado: {carta[3]}
Contenido:
{carta[4]}
        """
        tk.Label(modal, text=info.strip(), justify="left", font=("Segoe UI", 11), bg="white").pack(pady=20)
        styled_button(modal, "Cerrar", modal.destroy).pack(pady=10)

    # ==== EDITAR CARTA ====
    def edit_letter(self, carta_id):
        estado = get_letter_estado(carta_id)
        # Solo se puede editar si está en estado "borrador"
        if estado != "borrador":
            messagebox.showwarning("No editable", "Solo puedes editar cartas en estado 'borrador'.")
            return

        data = get_letter_edit(carta_id)

        modal = tk.Toplevel(self)
        modal.title("Editar Carta")
        modal.geometry("400x400")
        modal.transient(self)
        modal.grab_set()
        modal.configure(bg="white")

        tk.Label(modal, text="Contenido (resumen):", bg="white").pack(pady=5)
        txt_contenido = tk.Text(modal, height=6, width=40)
        txt_contenido.insert("1.0", data[2])  # Precargamos el contenido existente
        txt_contenido.pack()

        # Acción actualizar
        def actualizar():
            nuevo_contenido = txt_contenido.get("1.0", "end").strip()
            if not nuevo_contenido:
                messagebox.showerror("Error", "El contenido no puede estar vacío.")
                return

            update_letter_content(carta_id, nuevo_contenido)
            modal.destroy()
            self.load_data()

        styled_button(modal, "Actualizar", actualizar, INFO_COLOR).pack(pady=10)

    # ==== CAMBIAR ESTADO ====
    def change_estado(self, carta_id):
        estado = get_letter_estado(carta_id)

        nuevo_estado = None
        # Reglas de cambio de estado
        if estado == "borrador":
            nuevo_estado = "revisado"
        elif estado == "revisado":
            nuevo_estado = "enviado"
        else:
            messagebox.showinfo("Info", "Ya está en el estado final o archivado.")
            return

        # Actualizamos en BD
        update_letter_estado(carta_id, nuevo_estado)
        self.load_data()

    # ==== ELIMINAR CARTA ====
    def delete_letter(self, carta_id):
        estado = get_letter_estado(carta_id)
        if estado != "borrador":
            messagebox.showwarning("No permitido", "Solo se pueden eliminar cartas en estado 'borrador'.")
            return

        # Confirmación
        confirm = messagebox.askyesno("Confirmar", "¿Eliminar esta carta?")
        if confirm:
            delete_letter(carta_id)
            self.load_data()

    # ==== REPORTE POR DOLL ====
    def ver_reporte_dolls(self):
        resultados = get_doll_report()

        modal = tk.Toplevel(self)
        modal.title("Reporte por Doll")
        modal.geometry("500x300")
        modal.transient(self)
        modal.grab_set()
        modal.configure(bg="white")

        # Tabla de reporte
        tree = ttk.Treeview(modal, columns=("nombre", "cartas", "clientes"), show="headings")
        tree.heading("nombre", text="Doll")
        tree.heading("cartas", text="Cartas escritas")
        tree.heading("clientes", text="Clientes únicos")
        tree.pack(fill="both", expand=True)

        # Insertamos resultados en tabla
        for row in resultados:
            tree.insert("", "end", values=row)

        styled_button(modal, "Cerrar", modal.destroy).pack(pady=10)

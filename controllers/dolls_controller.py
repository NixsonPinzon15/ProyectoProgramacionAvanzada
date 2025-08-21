# Importamos la función de conexión a la base de datos
from config.database import get_connection


# ==== LISTAR TODAS LAS DOLLS ====
def get_all_dolls():
    conn = get_connection()                         # Abrir conexión
    cursor = conn.cursor()
    # Consulta: trae todas las columnas principales de la tabla dolls
    cursor.execute("SELECT id, nombre, edad, estado, cartas_escritas FROM dolls")
    rows = cursor.fetchall()                        # Obtener todas las filas
    conn.close()                                    # Cerrar conexión
    return rows                                     # Retornar resultado


# ==== OBTENER DOLL POR ID ====
def get_doll_by_id(doll_id):
    conn = get_connection()
    cursor = conn.cursor()
    # Consulta parametrizada por ID (evita inyección SQL)
    cursor.execute("SELECT nombre, edad, estado, cartas_escritas FROM dolls WHERE id = ?", (doll_id,))
    doll = cursor.fetchone()                        # Devuelve una sola fila
    conn.close()
    return doll


# ==== INSERTAR NUEVA DOLL ====
def insert_doll(nombre, edad, estado, cartas):
    conn = get_connection()
    cursor = conn.cursor()
    # Inserción de una nueva Doll
    cursor.execute("INSERT INTO dolls (nombre, edad, estado, cartas_escritas) VALUES (?, ?, ?, ?)",
                   (nombre, edad, estado, cartas))
    conn.commit()                                   # Guardar cambios
    conn.close()


# ==== ACTUALIZAR UNA DOLL EXISTENTE ====
def update_doll(doll_id, nombre, edad, estado, cartas):
    conn = get_connection()
    cursor = conn.cursor()
    # Actualizamos los campos de la Doll según su ID
    cursor.execute("""
        UPDATE dolls SET nombre = ?, edad = ?, estado = ?, cartas_escritas = ?
        WHERE id = ?
    """, (nombre, edad, estado, cartas, doll_id))
    conn.commit()                                   # Confirmar cambios
    conn.close()


# ==== ELIMINAR DOLL ====
def delete_doll(doll_id):
    conn = get_connection()
    cursor = conn.cursor()
    # Eliminación de una Doll según ID
    cursor.execute("DELETE FROM dolls WHERE id = ?", (doll_id,))
    conn.commit()                                   # Confirmar eliminación
    conn.close()


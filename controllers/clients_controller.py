# Importamos la función para conectarnos a la base de datos
from config.database import get_connection


# ==== LISTAR TODOS LOS CLIENTES ====
def get_all_clients():
    conn = get_connection()   # Abrir conexión
    cursor = conn.cursor()
    # Traer todos los clientes ordenados por nombre alfabéticamente
    cursor.execute("SELECT id, nombre, ciudad, motivo, contacto FROM clients ORDER BY nombre ASC")
    rows = cursor.fetchall()  # Obtener todas las filas
    conn.close()              # Cerrar conexión
    return rows


# ==== INSERTAR NUEVO CLIENTE ====
def insert_client(nombre, ciudad, motivo, contacto):
    conn = get_connection()
    cursor = conn.cursor()
    # Insert parametrizado (evita inyección SQL)
    cursor.execute("""
        INSERT INTO clients (nombre, ciudad, motivo, contacto)
        VALUES (?, ?, ?, ?)
    """, (nombre, ciudad, motivo, contacto))
    conn.commit()   # Guardar cambios
    conn.close()


# ==== OBTENER CLIENTE POR ID ====
def get_client_by_id(client_id):
    conn = get_connection()
    cursor = conn.cursor()
    # Traer los datos de un cliente específico según ID
    cursor.execute("SELECT nombre, ciudad, motivo, contacto FROM clients WHERE id = ?", (client_id,))
    client = cursor.fetchone()  # Devuelve una fila (o None)
    conn.close()
    return client


# ==== ACTUALIZAR CLIENTE ====
def update_client(client_id, nombre, ciudad, motivo, contacto):
    conn = get_connection()
    cursor = conn.cursor()
    # Actualizar datos del cliente en base a su ID
    cursor.execute("""
        UPDATE clients
        SET nombre = ?, ciudad = ?, motivo = ?, contacto = ?
        WHERE id = ?
    """, (nombre, ciudad, motivo, contacto, client_id))
    conn.commit()   # Guardar cambios
    conn.close()


# ==== ELIMINAR CLIENTE ====
def delete_client(client_id):
    conn = get_connection()
    cursor = conn.cursor()
    # Borrar cliente según su ID
    cursor.execute("DELETE FROM clients WHERE id = ?", (client_id,))
    conn.commit()   # Confirmar eliminación
    conn.close()

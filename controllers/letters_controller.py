# Conexión a la base de datos
from config.database import get_connection
# Para manejar fechas (fecha de creación de cartas)
from datetime import datetime


# ==== LISTAR CARTAS (con filtros opcionales por cliente y estado) ====
def get_all_letters(cliente_filtro="", estado_filtro=""):
    conn = get_connection()          # Abrimos conexión
    cursor = conn.cursor()

    # Consulta base: devuelve id y datos asociados (cliente, doll, fecha, estado y resumen del contenido)
    query = """
        SELECT l.id, c.nombre, d.nombre, l.fecha, l.estado, substr(l.contenido, 1, 40) || '...'
        FROM letters l
        JOIN clients c ON c.id = l.cliente_id
        JOIN dolls d ON d.id = l.doll_id
        WHERE 1=1
    """
    params = []  # Lista de parámetros para consulta parametrizada (evita SQL injection)

    # Si se proporcionó un filtro de cliente, agregamos condición con LIKE (insensible a mayúsculas)
    if cliente_filtro:
        query += " AND LOWER(c.nombre) LIKE ?"
        params.append(f"%{cliente_filtro}%")

    # Si se proporcionó filtro de estado, lo aplicamos exactamente
    if estado_filtro:
        query += " AND l.estado = ?"
        params.append(estado_filtro)

    # Orden descendente por fecha (más recientes primero)
    query += " ORDER BY l.fecha DESC"

    cursor.execute(query, params)  # Ejecutamos con parámetros
    rows = cursor.fetchall()       # Obtenemos todas las filas
    conn.close()                   # Cerramos conexión
    return rows


# ==== LISTAR CLIENTES (para combos, etc.) ====
def get_clientes():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nombre FROM clients")
    data = cursor.fetchall()
    conn.close()
    return data


# ==== LISTAR DOLLS DISPONIBLES ====
# Regla de negocio: solo Dolls activas y con menos de 5 cartas no archivadas asignadas
def get_dolls_disponibles():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT d.id, d.nombre
        FROM dolls d
        LEFT JOIN letters l ON d.id = l.doll_id AND l.estado != 'archivado'
        WHERE d.estado = 'activo'
        GROUP BY d.id
        HAVING COUNT(l.id) < 5
    """)
    data = cursor.fetchall()
    conn.close()
    return data


# ==== INSERTAR NUEVA CARTA ====
def insert_letter(cliente_id, doll_id, contenido):
    conn = get_connection()
    cursor = conn.cursor()
    fecha = datetime.now().strftime("%Y-%m-%d")  # Fecha en formato YYYY-MM-DD
    estado = "borrador"                          # Estado inicial por defecto

    # Insert parametrizado
    cursor.execute("""
        INSERT INTO letters (cliente_id, doll_id, fecha, estado, contenido)
        VALUES (?, ?, ?, ?, ?)
    """, (cliente_id, doll_id, fecha, estado, contenido))

    conn.commit()   # Guardamos cambios
    conn.close()


# ==== OBTENER DETALLE DE UNA CARTA (para ver) ====
def get_letter_by_id(letter_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT c.nombre, d.nombre, l.fecha, l.estado, l.contenido
        FROM letters l
        JOIN clients c ON c.id = l.cliente_id
        JOIN dolls d ON d.id = l.doll_id
        WHERE l.id = ?
    """, (letter_id,))
    carta = cursor.fetchone()  # Retorna una sola fila (o None)
    conn.close()
    return carta


# ==== OBTENER CAMPOS EDITABLES (para editar) ====
def get_letter_edit(letter_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT cliente_id, doll_id, contenido FROM letters WHERE id = ?", (letter_id,))
    data = cursor.fetchone()
    conn.close()
    return data


# ==== ACTUALIZAR CONTENIDO DE LA CARTA ====
def update_letter_content(letter_id, nuevo_contenido):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE letters SET contenido = ? WHERE id = ?", (nuevo_contenido, letter_id))
    conn.commit()
    conn.close()


# ==== OBTENER ESTADO ACTUAL ====
def get_letter_estado(letter_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT estado FROM letters WHERE id = ?", (letter_id,))
    estado = cursor.fetchone()[0]  # Extraemos el primer valor de la fila
    conn.close()
    return estado


# ==== ACTUALIZAR ESTADO ====
def update_letter_estado(letter_id, nuevo_estado):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE letters SET estado = ? WHERE id = ?", (nuevo_estado, letter_id))
    conn.commit()
    conn.close()


# ==== ELIMINAR CARTA ====
def delete_letter(letter_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM letters WHERE id = ?", (letter_id,))
    conn.commit()
    conn.close()


# ==== REPORTE POR DOLL ====
# Devuelve: nombre de la doll, total de cartas y número de clientes únicos a los que escribió
def get_doll_report():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT d.nombre,
               COUNT(l.id) AS total_cartas,
               COUNT(DISTINCT l.cliente_id) AS clientes_unicos
        FROM dolls d
        LEFT JOIN letters l ON l.doll_id = d.id
        GROUP BY d.id
    """)
    resultados = cursor.fetchall()
    conn.close()
    return resultados

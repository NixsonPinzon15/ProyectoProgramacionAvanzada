# ==== VALIDACIÓN DE DOLL ====
def validar_doll(nombre, edad, estado, cartas):
    # Verificar que todos los campos estén completos
    if not nombre or not edad or not estado or not cartas:
        return False, "Todos los campos son obligatorios."

    # Edad debe ser un número entero mayor o igual a 0
    if not edad.isdigit() or int(edad) < 0:
        return False, "La edad debe ser un número válido."

    # Estado válido: solo puede ser "activo" o "inactivo"
    if estado.lower() not in ["activo", "inactivo"]:
        return False, "El estado debe ser 'activo' o 'inactivo'."

    # Cantidad de cartas debe ser número entero mayor o igual a 0
    if not cartas.isdigit() or int(cartas) < 0:
        return False, "El número de cartas debe ser un número válido."

    # Si pasa todas las validaciones -> válido
    return True, ""


# ==== VALIDACIÓN DE CLIENTE ====
def validar_cliente(nombre, ciudad, motivo, contacto):
    # Todos los campos son obligatorios
    if not nombre or not ciudad or not motivo or not contacto:
        return False, "Todos los campos son obligatorios."
    
    # Si no hay errores -> válido
    return True, ""


# ==== VALIDACIÓN DE CARTA ====
def validar_carta(cliente_id, doll_id, contenido):
    # Debe seleccionarse un cliente y una Doll
    if not cliente_id or not doll_id:
        return False, "Debes seleccionar un cliente y una Doll."

    # El contenido no puede estar vacío ni solo espacios
    if not contenido.strip():
        return False, "El contenido no puede estar vacío."

    # Si todo está correcto -> válido
    return True, ""


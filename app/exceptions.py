# ============================================================
# EXCEPCIONES PERSONALIZADAS
# Define tipos específicos de errores para la aplicación
# ============================================================

class AppException(Exception):
    """Excepción base de la aplicación.
    
    Clase padre para todas las excepciones personalizadas.
    Permite capturar cualquier error específico de la aplicación.
    
    Example:
        >>> try:
        ...     validate_user_data(user)
        ... except AppException as e:
        ...     print(f"Error: {e}")
    """
    pass


# ============================================================
# EXCEPCIONES DE VALIDACIÓN (400 Bad Request)
# ============================================================

class ValidationError(AppException):
    """Error de validación de datos (formato incorrecto).
    
    Se lanza cuando los datos ingresados no cumplen con
    los requisitos de formato o validación básica.
    
    Ejemplo: Email inválido, nombre muy corto, fecha mal formateada.
    """
    pass


# ============================================================
# EXCEPCIONES DE RECURSOS NO ENCONTRADOS (404 Not Found)
# ============================================================

class ResourceNotFoundError(AppException):
    """Error cuando un recurso no existe.
    
    Clase padre para errores cuando se busca un recurso
    que no se encuentra en el sistema.
    """
    pass


class UserNotFoundError(ResourceNotFoundError):
    """Error específico cuando un usuario no existe.
    
    Se lanza cuando se intenta acceder a un usuario
    que no está registrado en el sistema.
    
    Example:
        >>> raise UserNotFoundError("Usuario 'usuario-123' no encontrado")
    """
    pass


class VehicleNotFoundError(ResourceNotFoundError):
    """Error específico cuando un vehículo no existe.
    
    Se lanza cuando se intenta acceder a un vehículo
    que no está registrado en el sistema.
    """
    pass


# ============================================================
# EXCEPCIONES DE CONFLICTO (409 Conflict)
# ============================================================

class ConflictError(AppException):
    """Error cuando hay un conflicto con recursos existentes.
    
    Clase padre para errores cuando existe un conflicto
    entre el recurso a crear y recursos existentes.
    """
    pass


class DuplicateEnrolmentError(ConflictError):
    """Error específico cuando una matrícula ya está registrada.
    
    Se lanza cuando se intenta registrar un vehículo
    con una matrícula que ya existe en el sistema.
    
    Example:
        >>> raise DuplicateEnrolmentError("La matrícula 'ABC1234' ya existe")
    """
    pass


# ============================================================
# EXCEPCIONES DE REGLAS DE NEGOCIO (400 Bad Request)
# ============================================================

class BusinessRuleError(AppException):
    """Error cuando se viola una regla de negocio.
    
    Clase padre para errores cuando la operación
    viola una regla de negocio del sistema.
    """
    pass


class InvalidLicenceError(BusinessRuleError):
    """Error cuando un usuario no tiene la licencia correcta.
    
    Se lanza cuando se intenta registrar un vehículo
    pero el propietario no tiene la licencia requerida.
    
    Ejemplo: Usuario con licencia A intenta registrar un coche (requiere B).
    
    Example:
        >>> raise InvalidLicenceError(
        ...     "El usuario no tiene licencia B para conducir un coche"
        ... )
    """
    pass
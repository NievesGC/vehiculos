import re
from datetime import datetime
from app.repositories.user_repository import (
    user_key_exists,
    get_user_by_key
)
from app.repositories.vehicle_repository import enrolment_exists

from app.exceptions import (
    ValidationError,
    UserNotFoundError,
    DuplicateEnrolmentError,
    InvalidLicenceError
)

# FUNCIONES DE VALIDACIÓN

# VALIDACIONES BÁSICAS DE FORMATO

MIN_LENGTH = 3
MAX_LENGTH = 50
VALID_LICENCES = ['A', 'B', 'C']
VALID_VEHICLES = ['coche', 'moto', 'camion']


def validate_length(text, min_len, max_len):
    """Valida que la longitud de un texto esté dentro del rango especificado.
    
    Args:
        text (str): Texto a validar.
        min_len (int): Longitud mínima permitida.
        max_len (int): Longitud máxima permitida.
    
    Returns:
        bool: True si la longitud es válida, False en caso contrario.
    """
    n = text.strip()
    return len(n) >= min_len and len(n) <= max_len

def only_letters(name):
    """Verifica que un texto contiene solo letras (sin números ni caracteres especiales).
    
    Args:
        name (str): Texto a verificar.
    
    Returns:
        bool: True si contiene solo letras, False en caso contrario.
    """
    name = name.replace(" ", "")
    
    for character in name:
        if not character.isalpha():
            return False
    
    return True

def validate_name(name):
    """Valida que el nombre sea válido (solo letras y longitud correcta).
    
    Args:
        name (str): Nombre a validar.
    
    Returns:
        bool: True si el nombre es válido, False en caso contrario.
    """
    n = name.strip()
    return only_letters(n) and validate_length(n, MIN_LENGTH, MAX_LENGTH)


def validate_brand_name(brand_name):
    """Valida que la marca o modelo sea válida (longitud correcta).
    
    Args:
        brand_name (str): Marca o modelo a validar.
    
    Returns:
        bool: True si es válida, False en caso contrario.
    """
    return validate_length(brand_name, MIN_LENGTH, MAX_LENGTH)


def validate_email(email):
    """Valida que el email tenga un formato válido.
    
    Utiliza expresión regular para validar el formato estándar de email.
    
    Args:
        email (str): Email a validar.
    
    Returns:
        bool: True si el email es válido, False en caso contrario.
    """
    patron = r'^[a-z0-9]+[a-z0-9._%+-]*@[a-z0-9.-]+\.[a-z]{2,}$'
    
    if re.match(patron, email.strip().lower()):
        return True
    else:
        return False

def validate_type_driving_licence(licence):
    """Valida que el tipo de licencia sea válido (A, B o C).
    
    Args:
        licence (str): Tipo de licencia a validar.
    
    Returns:
        bool: True si es válida, False en caso contrario.
    """
    return licence.strip().upper() in VALID_LICENCES

def validate_type_vehicle(vehicle):
    """Valida que el tipo de vehículo sea válido (coche, moto o camion).
    
    Args:
        vehicle (str): Tipo de vehículo a validar.
    
    Returns:
        bool: True si es válido, False en caso contrario.
        False
    """
    return vehicle.strip().lower() in VALID_VEHICLES

def validate_date_of_driving_license(date_str):
    """Valida que la fecha de licencia sea válida y no esté caducada.
    
    Args:
        date_str (str): Fecha a validar en formato DD/MM/YYYY.
    
    Returns:
        bool: True si la fecha es válida y no está caducada, False en caso contrario.
    
    Raises:
        No lanza excepciones, retorna False si hay error de formato.
    
    Example:
        >>> validate_date_of_driving_license("31/12/2026")
        True
        >>> validate_date_of_driving_license("31/12/2024")
        False  # Si hoy es 2025
    """
    try:
        date = datetime.strptime(date_str, "%d/%m/%Y")
    except ValueError:
        return False
    
    current_date = datetime.now()
    
    if date >= current_date:
        return True
    else:
        return False

def validate_enrolment(enrolment):
    """Valida que la matrícula tenga un formato válido.
    
    Acepta dos formatos: actual (1234 ABC) o antiguo (AB-1234-CD).
    
    Args:
        enrolment (str): Matrícula a validar.
    
    Returns:
        bool: True si la matrícula es válida, False en caso contrario.
    
    Example:
        >>> validate_enrolment("1234 ABC")
        True
        >>> validate_enrolment("AB-1234-CD")
        True
    """
    mat = enrolment.upper()
    
    actually_pattern = r'^\d{4}\s?[B-DF-HJ-NP-TV-Z]{3}$'
    old_pattern = r'^[A-Z]{1,2}-\d{4}-[A-Z]{1,2}$'
    
    if re.match(actually_pattern, mat) or re.match(old_pattern, mat):
        return True
    else:
        return False

# VALIDACIONES DE REGLAS DE NEGOCIO

def validate_owner_id_format(id_owner):
    """Valida que el ID del propietario tenga el formato correcto.
    
    El formato esperado es: usuario-X donde X es un número.
    
    Args:
        id_owner (str): ID del propietario a validar.
    
    Returns:
        bool: True si el formato es válido, False en caso contrario.
    
    Example:
        >>> validate_owner_id_format("usuario-123")
        True
        >>> validate_owner_id_format("user-123")
        False
    """
    id_owner = id_owner.strip()
    
    if not id_owner.startswith("usuario-"):
        return False
    
    number = id_owner[len("usuario-"):]
    
    if not number.isdigit():
        return False
    return True

def validate_owner_exists(id_owner):
    """Valida que el propietario existe."""
    if not user_key_exists(id_owner):
        raise UserNotFoundError(f"Propietario '{id_owner}' no encontrado")
    return True

def validate_enrolment_unique(enrolment):
    """Valida que la matrícula no esté duplicada."""
    if enrolment_exists(enrolment):
        raise DuplicateEnrolmentError(f"La matrícula '{enrolment}' ya está registrada")
    return True

def match_licence_vehicle(id_owner, type_vehicle):
    """Valida que el propietario tenga la licencia correcta."""
    user = get_user_by_key(id_owner)
    
    if not user:
        raise UserNotFoundError(f"Propietario '{id_owner}' no encontrado")
    
    if not user.can_drive(type_vehicle):
        raise InvalidLicenceError(
            "El propietario no tiene la licencia requerida para este tipo de vehículo"
        )
    
    return True


# FUNCIONES DE VALIDACIÓN COMPLETAS

def validate_user_data(user_data):
    """Valida todos los datos de un usuario.
    
    Realiza validaciones completas sobre nombre, email, tipo de licencia
    y fecha de caducidad del usuario.
    
    Args:
        user_data: Objeto con atributos name, email, type_licence, licence_expiry_date.
    
    Returns:
        bool: True si todos los datos son válidos.
    
    Raises:
        ValidationError: Si algún dato es inválido, incluye descripción del error.
    
    Example:
        >>> validate_user_data(user_request)
        True
    """
    if not validate_name(user_data.name):
        raise ValidationError("Nombre inválido: debe tener entre 3-25 caracteres y solo letras")
    
    if not validate_email(user_data.email):
        raise ValidationError("Email inválido: formato incorrecto")
    
    if not validate_type_driving_licence(user_data.type_licence):
        raise ValidationError("Tipo de licencia inválido: debe ser A, B o C")

    if not validate_date_of_driving_license(user_data.licence_expiry_date):
        raise ValidationError("Fecha inválida: debe ser DD/MM/YYYY y no estar caducada")
    
    return True

def validate_vehicle_data(vehicle_data):
    """Valida todos los datos de un vehículo.
    
    Realiza validaciones completas sobre marca, modelo, matrícula, tipo,
    propietario y licencia requerida.
    
    Args:
        vehicle_data: Objeto con atributos brand, model, enrolment, type_vehicle, owner_id.
    
    Returns:
        bool: True si todos los datos son válidos.
    
    Raises:
        ValidationError: Si hay error de formato.
        DuplicateEnrolmentError: Si la matrícula ya existe.
        UserNotFoundError: Si el propietario no existe.
        InvalidLicenceError: Si el propietario no tiene licencia válida.
    
    Example:
        >>> validate_vehicle_data(vehicle_request)
        True
    """
    
    if not validate_brand_name(vehicle_data.brand):
        raise ValidationError("Marca inválida: debe tener entre 2-50 caracteres")
    
    if not validate_brand_name(vehicle_data.model):
        raise ValidationError("Modelo inválido: debe tener entre 2-50 caracteres")
    
    if not validate_enrolment(vehicle_data.enrolment):
        raise ValidationError("Matrícula inválida: formato incorrecto (use 1234 ABC o AB-1234-CD)")
    
    # Esta función ya lanza DuplicateEnrolmentError
    validate_enrolment_unique(vehicle_data.enrolment)
    
    if not validate_type_vehicle(vehicle_data.type_vehicle):
        raise ValidationError("Tipo de vehículo inválido: debe ser coche, moto o camion")
    
    if not validate_owner_id_format(vehicle_data.owner_id):
        raise ValidationError("ID de propietario inválido: formato esperado 'usuario-X'")
    
    # Esta función ya lanza UserNotFoundError
    validate_owner_exists(vehicle_data.owner_id)
    
    # Esta función ya lanza InvalidLicenceError o UserNotFoundError
    match_licence_vehicle(vehicle_data.owner_id, vehicle_data.type_vehicle)
    
    return True

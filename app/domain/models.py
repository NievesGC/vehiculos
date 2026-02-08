from datetime import datetime

# MODELOS DE DOMINIO - ENTIDADES DEL NEGOCIO

LICENCE_REQUIREMENTS = {
    "coche": "B",
    "moto": "A",
    "camion": "C",
}

class User:
    """Modelo de dominio para un usuario con licencia de conducir.
    
    Representa a un usuario del sistema con su información personal,
    tipo de licencia y fecha de caducidad.
    
    """

    def __init__(self, id, name, email, type_licence, licence_expiry_date):
        """Inicializa una instancia de Usuario."""
        self.id = id
        self.name = name
        self.email = email
        self.type_licence = type_licence.upper()  # Siempre en mayúsculas
        self.licence_expiry_date = licence_expiry_date
    
    
    def to_dict(self):
        """Convierte el usuario a un diccionario.
        
        Returns:
            dict: Diccionario con los atributos del usuario.
        """
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "type_licence": self.type_licence,
            "licence_expiry_date": self.licence_expiry_date
        }
    
    @staticmethod
    def from_dict(data):
        """Crea un usuario desde un diccionario.
       
       Returns:
            User: Instancia de Usuario creada a partir del diccionario.
        """
        return User(
            id=data["id"],
            name=data["name"],
            email=data["email"],
            type_licence=data["type_licence"],
            licence_expiry_date=data["licence_expiry_date"]
        )
    
    def can_drive(self, vehicle_type):
        """Verifica si el usuario puede conducir un tipo de vehículo.
        
        Compara el tipo de licencia del usuario con el requerido para
        el tipo de vehículo especificado.
        
        Args:
            vehicle_type (str): Tipo de vehículo (coche, moto o camion).
        
        Returns:
            bool: True si tiene licencia válida para el vehículo, False en caso contrario.
        """
        required = LICENCE_REQUIREMENTS.get(vehicle_type.lower())
        return self.type_licence == required
    
    def is_licence_expired(self):
        """Verifica si la licencia del usuario ha caducado.
        
        Compara la fecha de caducidad con la fecha actual.
        
        Returns:
            bool: True si la licencia está caducada, False en caso contrario.
        
        Note:
            Retorna True si hay error al parsear la fecha (fecha inválida).
        """
        try:
            expiry_date = datetime.strptime(self.licence_expiry_date, "%d/%m/%Y")
            return expiry_date < datetime.now()
        except ValueError:
            return True  # Si hay error en la fecha, consideramos caducada
    
    def __repr__(self):
        """Representación en string del usuario.
        
        Returns:
            str: Representación legible del usuario.
        """
        return f"User(id={self.id}, name={self.name}, email={self.email})"


class Vehicle:
    """Modelo de dominio para un vehículo.
    
    Representa un vehículo registrado en el sistema con su información
    técnica y propietario.
    """
    
    def __init__(self, id, brand, model, enrolment, type_vehicle, owner_id):
        """Inicializa una instancia de Vehículo."""
        self.id = id
        self.brand = brand
        self.model = model
        self.enrolment = enrolment.upper()  # Matrícula siempre en mayúsculas
        self.type_vehicle = type_vehicle.lower()  # Tipo siempre en minúsculas
        self.owner_id = owner_id
    
    def to_dict(self):
        """Convierte el vehículo a un diccionario.
        
        Returns:
            dict: Diccionario con los atributos del vehículo.
        """
        return {
            "id": self.id,
            "brand": self.brand,
            "model": self.model,
            "enrolment": self.enrolment,
            "type_vehicle": self.type_vehicle,
            "owner_id": self.owner_id
        }
    
    @staticmethod
    def from_dict(data):
        """Crea un vehículo desde un diccionario.
        
        Returns:
            Vehicle: Instancia de Vehículo creada a partir del diccionario.
        """
        return Vehicle(
            id=data["id"],
            brand=data["brand"],
            model=data["model"],
            enrolment=data["enrolment"],
            type_vehicle=data["type_vehicle"],
            owner_id=data["owner_id"]
        )
    def get_required_licence(self):
        """Obtiene el tipo de licencia requerida para conducir este vehículo.
        
        Returns:
            str: Tipo de licencia requerida (A, B o C), o None si es desconocida.
        """
        return LICENCE_REQUIREMENTS.get(self.type_vehicle) 
    
    def __repr__(self):
        """Representación en string del vehículo."""
        return f"Vehicle(id={self.id}, brand={self.brand}, enrolment={self.enrolment})"


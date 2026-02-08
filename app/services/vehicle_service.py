
from app.domain.models import Vehicle
from app.repositories import vehicle_repository, user_repository
from app.repositories.base_repository import generate_uuid
from app.validators.validations import validate_vehicle_data, validate_owner_id_format
from app.exceptions import ( 
    ValidationError,
    UserNotFoundError,
    VehicleNotFoundError,
    DuplicateEnrolmentError,
    InvalidLicenceError
)

# SERVICIO DE VEHÍCULOS

# Capa de lógica de negocio para vehículos
# Orquesta validaciones, dominio y repositorios
"""
Servicio que maneja toda la lógica de negocio relacionada con vehículos

Responsabilidades:
- Validar datos de entrada
- Crear/actualizar/eliminar vehículos
- Consultar vehículos
- Aplicar reglas de negocio
"""


class VehicleService:
    
    def __init__(self, vehicle_repo, user_repo):
        self.vehicle_repo = vehicle_repo
        self.user_repo = user_repo

    def create_vehicle(self, vehicle_data):
        validate_vehicle_data(vehicle_data) # Validar datos y reglas de negocio)
        vehicle_id = generate_uuid()# Generar UUID
        # Crear entidad de dominio
        vehicle = Vehicle(
            id=vehicle_id,
            brand=vehicle_data.brand,
            model=vehicle_data.model,
            enrolment=vehicle_data.enrolment,
            type_vehicle=vehicle_data.type_vehicle,
            owner_id=vehicle_data.owner_id
        )     
        self.vehicle_repo.create_vehicle(vehicle) # Persistir
        return vehicle
    
    def get_vehicle_by_id(self, vehicle_id):
        return self.vehicle_repo.get_vehicle_by_id(vehicle_id)
    
    def get_all_vehicles(self):
        return self.vehicle_repo.get_all_vehicles()
    
    def get_vehicles_by_owner(self, owner_id):
        # Verificar que el propietario existe
        if not user_repository.user_key_exists(owner_id):
            raise UserNotFoundError(f"Propietario '{owner_id}' no encontrado") 
        
        return self.vehicle_repo.get_vehicles_by_owner(owner_id)
    

    def update_vehicle(self, vehicle_id, vehicle_data):
        existing_vehicle = self.vehicle_repo.get_vehicle_by_id(vehicle_id)
        
        if not existing_vehicle:
            raise ValueError(f"Vehículo con ID '{vehicle_id}' no encontrado")
        
        validate_vehicle_data(vehicle_data)

        updated_vehicle = Vehicle(
            id=existing_vehicle.id,
            brand=vehicle_data.brand,
            model=vehicle_data.model,
            enrolment=vehicle_data.enrolment,
            type_vehicle=vehicle_data.type_vehicle,
            owner_id=vehicle_data.owner_id
        )
        self.vehicle_repo.update_vehicle(vehicle_id, updated_vehicle)
        return updated_vehicle
    
    def delete_vehicle(self, vehicle_id):
        existing_vehicle = self.vehicle_repo.get_vehicle_by_id(vehicle_id)
        
        if not existing_vehicle:
            raise VehicleNotFoundError(f"Vehículo con ID '{vehicle_id}' no encontrado")
        
        return self.vehicle_repo.delete_vehicle(vehicle_id)
    
    
    def change_vehicle_owner(self, vehicle_id, new_owner_id):
        
        if not validate_owner_id_format(new_owner_id):
            raise ValidationError("ID de propietario inválido: formato esperado 'usuario-X'")

        vehicle = self.vehicle_repo.get_vehicle_by_id(vehicle_id)
        
        if not vehicle:
            raise ValueError(f"Vehículo con ID '{vehicle_id}' no encontrado")
        
        
        
        new_owner = user_repository.get_user_by_key(new_owner_id)
        
        if not new_owner:
            raise UserNotFoundError(f"Propietario '{new_owner_id}' no encontrado")  
        
        if not new_owner.can_drive(vehicle.type_vehicle):
            raise InvalidLicenceError(
                f"El nuevo propietario no tiene la licencia requerida "
                f"para un {vehicle.type_vehicle}"
            )
        
        if new_owner.is_licence_expired():
                raise InvalidLicenceError(
                    f"El nuevo propietario tiene la licencia caducada "
                    f"para {vehicle.type_vehicle}"
            )
        
        vehicle.owner_id = new_owner_id
        self.vehicle_repo.update_vehicle(vehicle_id, vehicle)
        return vehicle

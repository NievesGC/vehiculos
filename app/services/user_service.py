from app.domain.models import User
from app.repositories import user_repository
from app.repositories.base_repository import generate_uuid 
from app.validators.validations import validate_user_data
from app.exceptions import ValidationError, UserNotFoundError

# SERVICIO DE USUARIOS

# Capa de lógica de negocio para usuarios
# Orquesta validaciones, dominio y repositorios


"""
Servicio que maneja toda la lógica de negocio relacionada con usuarios

Responsabilidades:
- Validar datos de entrada
- Crear/actualizar/eliminar usuarios
- Consultar usuarios
- Aplicar reglas de negocio
"""

class UserService:

    def __init__(self, repository):
   
        self.repository = repository

    def create_user(self, user_data):

        # Validar datos
        validate_user_data(user_data)
        
        #Generar UUID
        user_id = generate_uuid()
        
        # Crear entidad de dominio
        user = User(
            id=user_id,
            name=user_data.name,
            email=user_data.email,
            type_licence=user_data.type_licence,
            licence_expiry_date=user_data.licence_expiry_date
        )
        
        # Persistir
        user_key = user_repository.create_user_owner(user)
        
        return user, user_key
    
    @staticmethod
    def get_user_by_key(user_key):

        return user_repository.get_user_by_key(user_key)
    
    @staticmethod
    def get_user_by_id(user_id): 

        return user_repository.get_user_by_id(user_id)
    
    @staticmethod
    def get_all_users():

        return user_repository.get_all_users()
    
    @staticmethod
    def update_user(user_key, user_data):

        existing_user = user_repository.get_user_by_key(user_key)
        
        if not existing_user:
            raise UserNotFoundError(f"Usuario '{user_key}' no encontrado")
        
        validate_user_data(user_data)
        
        updated_user = User(
            id=existing_user.id,
            name=user_data.name,
            email=user_data.email,
            type_licence=user_data.type_licence,
            licence_expiry_date=user_data.licence_expiry_date
        )
        user_repository.update_user(user_key, updated_user)
        
        return updated_user
    
    @staticmethod 
    def delete_user(user_key):
 
        if not user_repository.user_key_exists(user_key):
           raise UserNotFoundError(f"Usuario '{user_key}' no encontrado")
        
        return user_repository.delete_user(user_key)
    
    @staticmethod
    def check_user_can_drive(user_key, vehicle_type):
 
        user = user_repository.get_user_by_key(user_key)
        
        if not user:
            raise ValueError(f"Usuario '{user_key}' no encontrado")
        return user.can_drive(vehicle_type)
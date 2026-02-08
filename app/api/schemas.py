from pydantic import BaseModel, EmailStr, field_validator
from typing import Optional

# SCHEMAS (DTOs) PARA LA API


# SCHEMAS DE USUARIO

class UserCreateRequest(BaseModel):
    name: str
    email: str
    type_licence: str
    licence_expiry_date: str
    
    class Config:
        # Ejemplo para la documentación automática de Swagger
        json_schema_extra = {
            "example": {
                "name": "Juan Pérez",
                "email": "juan@example.com",
                "type_licence": "B",
                "licence_expiry_date": "31/12/2026"
            }
        }


class UserResponse(BaseModel):
    id: str
    name: str
    email: str
    type_licence: str
    licence_expiry_date: str
    user_key: Optional[str] = None  # La clave usuario-1, usuario-2, etc.
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "550e8400-e29b-41d4-a716-446655440000",
                "name": "Juan Pérez",
                "email": "juan@example.com",
                "type_licence": "B",
                "licence_expiry_date": "31/12/2025",
                "user_key": "usuario-1"
            }
        }


class UserListResponse(BaseModel):
    user_key: str
    id: str
    name: str
    email: str
    type_licence: str


# SCHEMAS DE VEHÍCULO


class VehicleCreateRequest(BaseModel):
    brand: str
    model: str
    enrolment: str
    type_vehicle: str
    owner_id: str  
    
    class Config:
        json_schema_extra = {
            "example": {
                "brand": "Toyota",
                "model": "Corolla",
                "enrolment": "1234 BSC",
                "type_vehicle": "coche",
                "owner_id": "usuario-1"
            }
        }


class VehicleResponse(BaseModel):
    id: str
    brand: str
    model: str
    enrolment: str
    type_vehicle: str
    owner_id: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "550e8400-e29b-41d4-a716-446655440000",
                "brand": "Toyota",
                "model": "Corolla",
                "enrolment": "1234 BSC",
                "type_vehicle": "coche",
                "owner_id": "usuario-1"
            }
        }


class VehicleListResponse(BaseModel):
    id: str
    brand: str
    model: str
    enrolment: str
    type_vehicle: str

class TransferResponse(BaseModel):
    new_owner_id:str

    class Config:
            json_schema_extra = {
        "example": {
            "new_owner_id": "usuario-1",
        }
    }
            
class TransferVehicleCreateRequest(BaseModel):
    new_owner_id:str

    class Config:
            json_schema_extra = {
        "example": {
            "new_owner_id": "usuario-1",
        }
    }

# SCHEMAS DE RESPUESTA GENÉRICOS


class ErrorResponse(BaseModel):
    detail: str
    error_code: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "detail": "Usuario no encontrado",
                "error_code": "USER_NOT_FOUND"
            }
        }


class SuccessResponse(BaseModel):
    message: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "message": "Operación completada exitosamente"
            }
        }

from fastapi import APIRouter, HTTPException, status
from typing import List, Dict
from app.api.schemas import (
    UserCreateRequest,
    UserResponse,
    VehicleCreateRequest,
    VehicleResponse,
    TransferVehicleCreateRequest,
    TransferResponse
)
from app.services.user_service import UserService
from app.services.vehicle_service import VehicleService
from app.repositories import user_repository, vehicle_repository
from app.exceptions import (
    ValidationError,
    UserNotFoundError,
    VehicleNotFoundError,
    DuplicateEnrolmentError,
    InvalidLicenceError,
    BusinessRuleError
)
# RUTAS/ENDPOINTS DE LA API REST

# Solo se encarga de recibir peticiones y devolver respuestas

router = APIRouter()

# INSTANCIAS DE SERVICIOS CON DEPENDENCIAS INYECTADAS
user_service = UserService(user_repository)
vehicle_service = VehicleService(vehicle_repository, user_repository)

# ENDPOINTS DE USUARIOS
@router.post(
    "/users",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Crear un nuevo usuario",
    tags=["Usuarios"]
)
def create_user(user_data: UserCreateRequest): 
    try:
        user, user_key = user_service.create_user(user_data) #Se valida y crea la entidad
        
        return UserResponse(
            id=user.id,
            name=user.name,
            email=user.email,
            type_licence=user.type_licence,
            licence_expiry_date=user.licence_expiry_date,
            user_key=user_key
        )
    
    except ValidationError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error interno del servidor: {str(e)}"
        )


# ENDPOINTS DE VEHÍCULOS

@router.post(
    "/vehicles",
    response_model=VehicleResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Crear un nuevo vehículo",
    tags=["Vehículos"]
)
def create_vehicle(vehicle_data: VehicleCreateRequest):
    try:
        vehicle = vehicle_service.create_vehicle(vehicle_data) #Se valida y crea la entidad
        
        return VehicleResponse(
            id=vehicle.id,
            brand=vehicle.brand,
            model=vehicle.model,
            enrolment=vehicle.enrolment,
            type_vehicle=vehicle.type_vehicle,
            owner_id=vehicle.owner_id
        )
    
    
    except (UserNotFoundError, VehicleNotFoundError) as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, #Usuario o vehículo no encontrado
            detail=str(e)
        )
    
    
    except DuplicateEnrolmentError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, # Matrícula duplicada
            detail=str(e)
        )
    
    
    except (ValidationError, InvalidLicenceError, BusinessRuleError) as e: # Validación o reglas de negocio
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error interno del servidor: {str(e)}"
        )



@router.put(
    "/vehicles/{vehicle_id}/owner",
    response_model=TransferResponse,
    summary="Transferir propiedad de un vehículo",
    tags=["Vehículos"]
)
def change_vehicle_owner(vehicle_id: str, new_owner: TransferVehicleCreateRequest):
    try:  
        updated_vehicle = vehicle_service.change_vehicle_owner(vehicle_id, new_owner.new_owner_id) #Valida y maneja el error desde change_vehicle_owner
        
        return TransferResponse(
            new_owner_id=updated_vehicle.owner_id
            )
    
    except (ValidationError) as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, #Formato incorrecto
            detail=str(e)
        )

    except (UserNotFoundError) as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, #Usuario no encontrado
            detail=str(e)
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al obtener vehículo: {str(e)}"
        )



@router.get(
    "/users/{owner_id}/vehicles",
    response_model=List[Dict],
    summary="Obtener vehículos de un propietario",
    tags=["Vehículos"]
)
def get_vehicles_by_owner(owner_id: str):
    try:
        vehicles = vehicle_service.get_vehicles_by_owner(owner_id)
        vehicles_dict = [v.to_dict() for v in vehicles]
        return vehicles_dict
    
    except UserNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,#Usuario no encontrado
            detail=str(e)
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al obtener vehículos: {str(e)}"
        )
    




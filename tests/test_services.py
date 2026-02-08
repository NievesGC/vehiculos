# ============================================================
# TESTS DE INTEGRACIÓN PARA SERVICIOS
# Prueban que Service + Repository funcionan juntos
# ============================================================

import pytest
import json
import os

from app.services.user_service import UserService
from app.services.vehicle_service import VehicleService
from app.repositories import user_repository, vehicle_repository
from app.api.schemas import UserCreateRequest, VehicleCreateRequest
from app.exceptions import (
    ValidationError,
    UserNotFoundError,
    VehicleNotFoundError,
    DuplicateEnrolmentError,
    InvalidLicenceError
)

# ============================================================
# FIXTURES - Preparación y limpieza de datos
# ============================================================

# Rutas de los archivos de datos
USERS_FILE = "data_test/users.json"
VEHICLES_FILE = "data_test/vehicles.json"


# Rutas de los archivos de datos
USERS_FILE = "data/users.json"
VEHICLES_FILE = "data/vehicles.json"


@pytest.fixture(autouse=True)
def limpiar_datos():
    """
    Fixture que limpia los archivos JSON antes y después de cada test.
    
    Esto asegura que cada test empiece con datos limpios
    y no afecte a otros tests.
    """

    os.makedirs("data", exist_ok=True)
    # ANTES del test: Guardar datos originales
    users_backup = None
    vehicles_backup = None
    
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r") as f:
            users_backup = json.load(f)
    
    if os.path.exists(VEHICLES_FILE):
        with open(VEHICLES_FILE, "r") as f:
            vehicles_backup = json.load(f)
    
    # Limpiar archivos para el test
    with open(USERS_FILE, "w") as f:
        json.dump({}, f)
    
    with open(VEHICLES_FILE, "w") as f:
        json.dump([], f)
    
    # Ejecutar el test
    yield
    
    # DESPUÉS del test: Restaurar datos originales
    if users_backup is not None:
        with open(USERS_FILE, "w") as f:
            json.dump(users_backup, f, indent=4, ensure_ascii=False)
    else:
        with open(USERS_FILE, "w") as f:
            json.dump({}, f)
    
    if vehicles_backup is not None:
        with open(VEHICLES_FILE, "w") as f:
            json.dump(vehicles_backup, f, indent=4, ensure_ascii=False)
    else:
        with open(VEHICLES_FILE, "w") as f:
            json.dump([], f)


@pytest.fixture
def user_service():
    """Fixture que crea una instancia del servicio de usuarios."""
    return UserService(user_repository)


@pytest.fixture
def vehicle_service():
    """Fixture que crea una instancia del servicio de vehículos."""
    return VehicleService(vehicle_repository, user_repository)


@pytest.fixture
def usuario_valido():
    """Fixture con datos de usuario válido."""
    return UserCreateRequest(
        name="Rizos Test",
        email="rizos@test.com",
        type_licence="B",
        licence_expiry_date="31/12/2026"
    )


@pytest.fixture
def vehiculo_valido():
    """Fixture con datos de vehículo válido."""
    return VehicleCreateRequest(
        brand="Toyota",
        model="Corolla",
        enrolment="1234 BCD",
        type_vehicle="coche",
        owner_id="usuario-1"
    )


# ============================================================
# TESTS PARA USER SERVICE
# ============================================================

class TestUserServiceCreateUser:
    """Tests para UserService.create_user()"""
    
    def test_crear_usuario_exitoso(self, user_service, usuario_valido):
        """Crear usuario con datos válidos funciona."""
        user, user_key = user_service.create_user(usuario_valido)
        
        assert user.name == "Rizos Test"
        assert user.email == "rizos@test.com"
        assert user.type_licence == "B"
        assert user_key == "usuario-1"
    
    def test_crear_usuario_genera_uuid(self, user_service, usuario_valido):
        """El usuario creado tiene un UUID válido."""
        user, user_key = user_service.create_user(usuario_valido)
        
        assert user.id is not None
        assert len(user.id) == 36  # Formato UUID
    
    def test_crear_segundo_usuario_incrementa_key(self,   user_service):
        """El segundo usuario tiene key usuario-2."""
        # Crear primer usuario
        user1_data = UserCreateRequest(
            name="Usuario Uno",
            email="uno@test.com",
            type_licence="A",
            licence_expiry_date="31/12/2026"
        )
        user_service.create_user(user1_data)
        
        # Crear segundo usuario
        user2_data = UserCreateRequest(
            name="Usuario Dos",
            email="dos@test.com",
            type_licence="B",
            licence_expiry_date="31/12/2026"
        )
        user2, user2_key = user_service.create_user(user2_data)
        
        assert user2_key == "usuario-2"
    
    def test_crear_usuario_nombre_invalido_falla(self, user_service):
        """Crear usuario con nombre inválido lanza error."""
        user_data = UserCreateRequest(
            name="AB",  # Muy corto
            email="test@test.com",
            type_licence="B",
            licence_expiry_date="31/12/2026"
        )
        
        with pytest.raises(ValidationError) as excinfo:
            user_service.create_user(user_data)
            
            assert "Nombre inválido" in str(excinfo.value)
    
    def test_crear_usuario_email_invalido_falla(self, user_service):
        """Crear usuario con email inválido lanza error."""
        user_data = UserCreateRequest(
            name="Rizos Test",
            email="email-sin-arroba",
            type_licence="B",
            licence_expiry_date="31/12/2026"
        )
        
        with pytest.raises(ValidationError) as excinfo:
            user_service.create_user(user_data)
        
        assert "Email inválido" in str(excinfo.value)
    
    def test_crear_usuario_licencia_invalida_falla(self, user_service):
        """Crear usuario con licencia inválida lanza error."""
        user_data = UserCreateRequest(
            name="Rizos Test",
            email="rizos@test.com",
            type_licence="X",  # No existe
            licence_expiry_date="31/12/2026"
        )
        
        with pytest.raises(ValidationError) as excinfo:
            user_service.create_user(user_data)
        
        assert "Tipo de licencia inválido" in str(excinfo.value)


class TestUserServiceGetUser:
    """Tests para UserService.get_user_by_key()"""
    
    def test_obtener_usuario_existente(self, user_service, usuario_valido):
        """Obtener usuario existente devuelve el usuario."""
        # Crear usuario primero
        user_service.create_user(usuario_valido)
        
        # Obtener usuario
        user = user_service.get_user_by_key("usuario-1")
        
        assert user is not None
        assert user.name == "Rizos Test"
    
    def test_obtener_usuario_no_existente(self, user_service):
        """Obtener usuario que no existe devuelve None."""
        user = user_service.get_user_by_key("usuario-999")
        
        assert user is None


class TestUserServiceGetAllUsers:
    """Tests para UserService.get_all_users()"""
    
    def test_obtener_todos_sin_usuarios(self, user_service):
        """Sin usuarios devuelve diccionario vacío."""
        users = user_service.get_all_users()
        
        assert users == {}
    
    def test_obtener_todos_con_usuarios(self, user_service, usuario_valido):
        """Con usuarios devuelve diccionario con usuarios."""
        user_service.create_user(usuario_valido)
        
        users = user_service.get_all_users()
        
        assert "usuario-1" in users
        assert users["usuario-1"]["name"] == "Rizos Test"


# ============================================================
# TESTS PARA VEHICLE SERVICE
# ============================================================

class TestVehicleServiceCreateVehicle:
    """Tests para VehicleService.create_vehicle()"""
    
    def test_crear_vehiculo_exitoso(self, user_service, vehicle_service, usuario_valido, vehiculo_valido):
        """Crear vehículo con datos válidos funciona."""
        # Primero crear el propietario
        user_service.create_user(usuario_valido)
        
        # Crear vehículo
        vehicle = vehicle_service.create_vehicle(vehiculo_valido)
        
        assert vehicle.brand == "Toyota"
        assert vehicle.model == "Corolla"
        assert vehicle.owner_id == "usuario-1"
    
    def test_crear_vehiculo_sin_propietario_falla(self, vehicle_service, vehiculo_valido):
        """Crear vehículo sin propietario existente falla."""
        with pytest.raises(UserNotFoundError) as excinfo:
            vehicle_service.create_vehicle(vehiculo_valido)
        
        assert "no encontrado" in str(excinfo.value)
    
    def test_crear_vehiculo_matricula_duplicada_falla(self, user_service, vehicle_service, usuario_valido, vehiculo_valido):
        """Crear vehículo con matrícula duplicada falla."""
        # Crear propietario
        user_service.create_user(usuario_valido)
        
        # Crear primer vehículo
        vehicle_service.create_vehicle(vehiculo_valido)
        
        # Intentar crear otro con misma matrícula
        vehiculo_duplicado = VehicleCreateRequest(
            brand="Honda",
            model="Civic",
            enrolment="1234 BCD",  # Misma matrícula
            type_vehicle="coche",
            owner_id="usuario-1"
        )
        
        with pytest.raises(DuplicateEnrolmentError) as excinfo:
            vehicle_service.create_vehicle(vehiculo_duplicado)
        
        assert "ya está registrada" in str(excinfo.value)
    
    def test_crear_vehiculo_licencia_incorrecta_falla(self, user_service, vehicle_service):
        """Usuario con licencia B no puede tener moto."""
        # Crear usuario con licencia B
        user_data = UserCreateRequest(
            name="Usuario Coche",
            email="coche@test.com",
            type_licence="B",  # Solo puede conducir coches
            licence_expiry_date="31/12/2026"
        )
        user_service.create_user(user_data)
        
        # Intentar crear una moto
        moto_data = VehicleCreateRequest(
            brand="Honda",
            model="CBR",
            enrolment="5678 FGH",
            type_vehicle="moto",  # Requiere licencia A
            owner_id="usuario-1"
        )
        
        with pytest.raises(InvalidLicenceError) as excinfo:
            vehicle_service.create_vehicle(moto_data)
        
        assert "licencia requerida" in str(excinfo.value)


class TestVehicleServiceGetVehicle:
    """Tests para VehicleService.get_vehicle_by_id()"""
    
    def test_obtener_vehiculo_existente(self,  user_service, vehicle_service, usuario_valido, vehiculo_valido):
        """Obtener vehículo existente devuelve el vehículo."""
        user_service.create_user(usuario_valido)
        vehicle = vehicle_service.create_vehicle(vehiculo_valido)
        
        # Obtener por ID
        found = vehicle_service.get_vehicle_by_id(vehicle.id)
        
        assert found is not None
        assert found.brand == "Toyota"
    
    def test_obtener_vehiculo_no_existente(self,  vehicle_service):
        """Obtener vehículo que no existe devuelve None."""
        vehicle = vehicle_service.get_vehicle_by_id("id-inexistente")
        
        assert vehicle is None


class TestVehicleServiceGetByOwner:
    """Tests para VehicleService.get_vehicles_by_owner()"""
    
    def test_obtener_vehiculos_de_propietario(self, user_service, vehicle_service, usuario_valido, vehiculo_valido):
        """Obtener vehículos de un propietario funciona."""
        user_service.create_user(usuario_valido)
        vehicle_service.create_vehicle(vehiculo_valido)
        
        vehicles = vehicle_service.get_vehicles_by_owner("usuario-1")
        
        assert len(vehicles) == 1
        assert vehicles[0].brand == "Toyota"
    
    def test_propietario_sin_vehiculos(self,  user_service, vehicle_service, usuario_valido):
        """Propietario sin vehículos devuelve lista vacía."""
        user_service.create_user(usuario_valido)
        
        vehicles = vehicle_service.get_vehicles_by_owner("usuario-1")
        
        assert vehicles == []
    
    def test_propietario_no_existente_falla(self, vehicle_service):
        """Buscar vehículos de propietario inexistente falla."""
        with pytest.raises(UserNotFoundError) as excinfo:
            vehicle_service.get_vehicles_by_owner("usuario-999")
        
        assert "no encontrado" in str(excinfo.value)

class TestVehicleServiceChangeOwner:
    """Tests para VehicleService.change_vehicle_owner()"""
    
    def test_cambiar_propietario_exitoso(self, user_service, vehicle_service, usuario_valido, vehiculo_valido):
        """Cambiar propietario con datos válidos funciona."""
        # Crear propietario original (usuario-1)
        _, user_key_1 = user_service.create_user(usuario_valido)
        assert user_key_1 == "usuario-1"

        # Crear nuevo propietario (usuario-2) con licencia válida para coche
        nuevo_propietario = UserCreateRequest(
            name="Nuevo Propietario",
            email="nuevo@test.com",
            type_licence="B",
            licence_expiry_date="31/12/2026",
        )
        _, user_key_2 = user_service.create_user(nuevo_propietario)
        assert user_key_2 == "usuario-2"

        # Crear vehículo a nombre del propietario original
        vehicle = vehicle_service.create_vehicle(vehiculo_valido)
        assert vehicle.owner_id == "usuario-1"

        # Ejecutar caso de uso: cambiar propietario a usuario-2
        updated = vehicle_service.change_vehicle_owner(vehicle.id, "usuario-2")

        # Comprobar que se actualiza el owner_id
        assert updated.owner_id == "usuario-2"

        # Comprobar que el cambio se ha persistido
        saved = vehicle_service.get_vehicle_by_id(vehicle.id)
        assert saved.owner_id == "usuario-2"

    def test_cambiar_propietario_usuario_no_existe(self, user_service, vehicle_service, usuario_valido, vehiculo_valido):
        """Nuevo propietario inexistente lanza UserNotFoundError."""
        # Crear propietario original y vehículo válidos
        user_service.create_user(usuario_valido)      # usuario-1
        vehicle = vehicle_service.create_vehicle(vehiculo_valido)

        # Intentar transferir a un propietario que no existe
        with pytest.raises(UserNotFoundError) as excinfo:
            vehicle_service.change_vehicle_owner(
                vehicle.id,
                "usuario-999",  # Formato correcto pero no existe
            )

        assert "no encontrado" in str(excinfo.value)
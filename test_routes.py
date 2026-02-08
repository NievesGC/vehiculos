# ============================================================
# TESTS DE ENDPOINTS (API / E2E)
# Prueban las rutas HTTP completas
# ============================================================

import pytest
import json
import os

from fastapi.testclient import TestClient
from app.main import app


# ============================================================
# CONFIGURACIÓN
# ============================================================

# Cliente de pruebas - simula peticiones HTTP
client = TestClient(app)

# Rutas de archivos de datos
USERS_FILE = "data_test/users.json"
VEHICLES_FILE = "data_test/vehicles.json"


@pytest.fixture(autouse=True)
def limpiar_datos():
    """
    Fixture que se ejecuta automáticamente antes de cada test.
    Crea archivos JSON limpios en una carpeta de test separada.
    """
    # Crear carpeta de test si no existe
    os.makedirs("data_test", exist_ok=True)
    
    # Inicializar archivos vacíos para el test
    with open(USERS_FILE, "w") as f:
        json.dump({}, f)
    
    with open(VEHICLES_FILE, "w") as f:
        json.dump([], f)
    
    yield
    
    # Limpiar archivos después del test
    if os.path.exists(USERS_FILE):
        os.remove(USERS_FILE)
    if os.path.exists(VEHICLES_FILE):
        os.remove(VEHICLES_FILE)
    
    # Limpiar carpeta si está vacía
    try:
        os.rmdir("data_test")
    except OSError:
        pass


# ============================================================
# TESTS PARA ENDPOINT DE HEALTH CHECK
# ============================================================

class TestHealthCheck:
    """Tests para los endpoints de health check."""
    
    def test_root_endpoint(self):
        """GET / devuelve status online."""
        response = client.get("/")
        
        assert response.status_code == 200
        assert response.json()["status"] == "online"
    
    def test_health_endpoint(self):
        """GET /health devuelve status healthy."""
        response = client.get("/health")
        
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"


# ============================================================
# TESTS PARA ENDPOINTS DE USUARIOS
# ============================================================

class TestCreateUser:
    """Tests para POST /api/v1/users"""
    
    def test_crear_usuario_exitoso(self):
        """POST /users con datos válidos devuelve 201."""
        response = client.post(
            "/api/v1/users",
            json={
                "name": "Rizos Test",
                "email": "rizos@test.com",
                "type_licence": "B",
                "licence_expiry_date": "31/12/2026"
            }
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "Rizos Test"
        assert data["email"] == "rizos@test.com"
        assert data["user_key"] == "usuario-1"
    
    def test_crear_usuario_devuelve_uuid(self):
        """POST /users genera un UUID para el usuario."""
        response = client.post(
            "/api/v1/users",
            json={
                "name": "Rizos Test",
                "email": "rizos@test.com",
                "type_licence": "B",
                "licence_expiry_date": "31/12/2026"
            }
        )
        
        data = response.json()
        assert "id" in data
        assert len(data["id"]) == 36  # Formato UUID
    
    def test_crear_usuario_nombre_invalido(self):
        """POST /users con nombre inválido devuelve 400."""
        response = client.post(
            "/api/v1/users",
            json={
                "name": "AB",  # Muy corto
                "email": "rizos@test.com",
                "type_licence": "B",
                "licence_expiry_date": "31/12/2026"
            }
        )
        
        assert response.status_code == 400
        assert "Nombre inválido" in response.json()["detail"]
    
    def test_crear_usuario_email_invalido(self):
        """POST /users con email inválido devuelve 400."""
        response = client.post(
            "/api/v1/users",
            json={
                "name": "Rizos Test",
                "email": "email-sin-arroba",
                "type_licence": "B",
                "licence_expiry_date": "31/12/2026"
            }
        )
        
        assert response.status_code == 400
        assert "Email inválido" in response.json()["detail"]
    
    def test_crear_usuario_licencia_invalida(self):
        """POST /users con licencia inválida devuelve 400."""
        response = client.post(
            "/api/v1/users",
            json={
                "name": "Rizos Test",
                "email": "rizos@test.com",
                "type_licence": "X",  # No existe
                "licence_expiry_date": "31/12/2026"
            }
        )
        
        assert response.status_code == 400
        assert "licencia inválido" in response.json()["detail"]
    
    def test_crear_usuario_fecha_caducada(self):
        """POST /users con fecha caducada devuelve 400."""
        response = client.post(
            "/api/v1/users",
            json={
                "name": "Rizos Test",
                "email": "rizos@test.com",
                "type_licence": "B",
                "licence_expiry_date": "01/01/2020"  # Pasada
            }
        )
        
        assert response.status_code == 400
        assert "Fecha inválida" in response.json()["detail"]



# ============================================================
# TESTS PARA ENDPOINTS DE VEHÍCULOS
# ============================================================

class TestCreateVehicle:
    """Tests para POST /api/v1/vehicles"""
    
    def test_crear_vehiculo_exitoso(self):
        """POST /vehicles con datos válidos devuelve 201."""
        # Crear propietario primero
        client.post(
            "/api/v1/users",
            json={
                "name": "Rizos Test",
                "email": "rizos@test.com",
                "type_licence": "B",
                "licence_expiry_date": "31/12/2026"
            }
        )
        
        # Crear vehículo
        response = client.post(
            "/api/v1/vehicles",
            json={
                "brand": "Toyota",
                "model": "Corolla",
                "enrolment": "1234 BCD",
                "type_vehicle": "coche",
                "owner_id": "usuario-1"
            }
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["brand"] == "Toyota"
        assert data["owner_id"] == "usuario-1"
    
    def test_crear_vehiculo_propietario_no_existe(self):
        """POST /vehicles con propietario inexistente devuelve 404."""
        response = client.post(
            "/api/v1/vehicles",
            json={
                "brand": "Toyota",
                "model": "Corolla",
                "enrolment": "1234 BCD",
                "type_vehicle": "coche",
                "owner_id": "usuario-999"
            }
        )
        
        assert response.status_code == 404
        assert "no encontrado" in response.json()["detail"]
    
    def test_crear_vehiculo_matricula_duplicada(self):
        """POST /vehicles con matrícula duplicada devuelve 409."""
        # Crear propietario
        client.post(
            "/api/v1/users",
            json={
                "name": "Rizos Test",
                "email": "rizos@test.com",
                "type_licence": "B",
                "licence_expiry_date": "31/12/2026"
            }
        )
        
        # Crear primer vehículo
        client.post(
            "/api/v1/vehicles",
            json={
                "brand": "Toyota",
                "model": "Corolla",
                "enrolment": "1234 BCD",
                "type_vehicle": "coche",
                "owner_id": "usuario-1"
            }
        )
        
        # Intentar crear otro con misma matrícula
        response = client.post(
            "/api/v1/vehicles",
            json={
                "brand": "Honda",
                "model": "Civic",
                "enrolment": "1234 BCD",
                "type_vehicle": "coche",
                "owner_id": "usuario-1"
            }
        )
        
        assert response.status_code == 409
        assert "ya está registrada" in response.json()["detail"]
    
    def test_crear_vehiculo_licencia_incorrecta(self):
        """POST /vehicles con licencia incorrecta devuelve 400."""
        # Crear propietario con licencia B (coches)
        client.post(
            "/api/v1/users",
            json={
                "name": "Rizos Test",
                "email": "rizos@test.com",
                "type_licence": "B",
                "licence_expiry_date": "31/12/2026"
            }
        )
        
        # Intentar crear moto (requiere licencia A)
        response = client.post(
            "/api/v1/vehicles",
            json={
                "brand": "Honda",
                "model": "CBR",
                "enrolment": "5678 FGH",
                "type_vehicle": "moto",
                "owner_id": "usuario-1"
            }
        )
        
        assert response.status_code == 400
        assert "licencia requerida" in response.json()["detail"]



class TestGetVehiclesByOwner:
    """Tests para GET /api/v1/users/{owner_id}/vehicles"""
    
    def test_obtener_vehiculos_de_propietario(self):
        """GET /users/{id}/vehicles devuelve vehículos del propietario."""
        # Crear propietario y vehículo
        client.post(
            "/api/v1/users",
            json={
                "name": "Rizos Test",
                "email": "rizos@test.com",
                "type_licence": "B",
                "licence_expiry_date": "31/12/2026"
            }
        )
        client.post(
            "/api/v1/vehicles",
            json={
                "brand": "Toyota",
                "model": "Corolla",
                "enrolment": "1234 BCD",
                "type_vehicle": "coche",
                "owner_id": "usuario-1"
            }
        )
        
        response = client.get("/api/v1/users/usuario-1/vehicles")
        
        assert response.status_code == 200
        assert len(response.json()) == 1
        assert response.json()[0]["brand"] == "Toyota"
    
    def test_propietario_no_existente(self):
        """GET /users/{id}/vehicles con propietario inexistente devuelve 404."""
        response = client.get("/api/v1/users/usuario-999/vehicles")
        
        assert response.status_code == 404



class TestChangeVehicleOwner:
    """Tests para PUT /api/v1/vehicles/{vehicle_id}"""
    
    def test_cambiar_propietario_exitoso(self):
        """PUT /vehicles/{id} con datos válidos devuelve 200."""
        # Crear primer propietario
        client.post(
            "/api/v1/users",
            json={
                "name": "Rizos Test",
                "email": "rizos@test.com",
                "type_licence": "B",
                "licence_expiry_date": "31/12/2026"
            }
        )
        
        # Crear segundo propietario
        client.post(
            "/api/v1/users",
            json={
                "name": "Carlos Test",
                "email": "carlos@test.com",
                "type_licence": "B",
                "licence_expiry_date": "31/12/2027"
            }
        )
        
        # Crear vehículo
        vehicle_response = client.post(
            "/api/v1/vehicles",
            json={
                "brand": "Toyota",
                "model": "Corolla",
                "enrolment": "1234 BCD",
                "type_vehicle": "coche",
                "owner_id": "usuario-1"
            }
        )
        vehicle_id = vehicle_response.json()["id"]
        
        # Cambiar propietario
        response = client.put(
            f"/api/v1/vehicles/{vehicle_id}",
            json={
                "new_owner_id": "usuario-2"
            }
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["new_owner_id"] == "usuario-2"
    
    def test_cambiar_propietario_nuevo_propietario_no_existe(self):
        """PUT /vehicles/{id} con nuevo propietario inexistente devuelve 404."""
        # Crear propietario original
        client.post(
            "/api/v1/users",
            json={
                "name": "Rizos Test",
                "email": "rizos@test.com",
                "type_licence": "B",
                "licence_expiry_date": "31/12/2026"
            }
        )
        
        # Crear vehículo
        vehicle_response = client.post(
            "/api/v1/vehicles",
            json={
                "brand": "Toyota",
                "model": "Corolla",
                "enrolment": "1234 BCD",
                "type_vehicle": "coche",
                "owner_id": "usuario-1"
            }
        )
        vehicle_id = vehicle_response.json()["id"]
        
        # Intentar cambiar a propietario inexistente
        response = client.put(
            f"/api/v1/vehicles/{vehicle_id}",
            json={
                "new_owner_id": "usuario-999"
            }
        )
        
        assert response.status_code == 404
        assert "no encontrado" in response.json()["detail"]
    
    def test_cambiar_propietario_nuevo_propietario_sin_licencia(self):
        """PUT /vehicles/{id} con propietario sin licencia adecuada devuelve 400."""
        # Crear primer propietario con licencia B
        client.post(
            "/api/v1/users",
            json={
                "name": "Rizos Test",
                "email": "rizos@test.com",
                "type_licence": "B+A",
                "licence_expiry_date": "31/12/2026"
            }
        )
        
        # Crear segundo propietario con licencia B (solo coches)
        client.post(
            "/api/v1/users",
            json={
                "name": "Carlos Test",
                "email": "carlos@test.com",
                "type_licence": "B",
                "licence_expiry_date": "31/12/2027"
            }
        )
        
        # Crear moto (requiere licencia A)
        vehicle_response = client.post(
            "/api/v1/vehicles",
            json={
                "brand": "Honda",
                "model": "CBR",
                "enrolment": "5678 FGH",
                "type_vehicle": "moto",
                "owner_id": "usuario-1"
            }
        )
        vehicle_id = vehicle_response.json()["id"]
        
        # Intentar transferir a usuario sin licencia adecuada
        response = client.put(
            f"/api/v1/vehicles/{vehicle_id}",
            json={
                "new_owner_id": "usuario-2"
            }
        )
        
        assert response.status_code == 400
        assert "licencia requerida" in response.json()["detail"]

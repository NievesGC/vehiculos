# ============================================================
# TESTS UNITARIOS PARA MODELOS (DOMINIO)
# Probamos las entidades User y Vehicle
# ============================================================

import pytest
from datetime import datetime, timedelta
from app.domain.models import User, Vehicle


# ============================================================
# TESTS PARA LA CLASE USER
# ============================================================

class TestUserInit:
    """Tests para la creación de usuarios."""
    
    def test_crear_usuario_basico(self):
        """Usuario se crea con todos los atributos."""
        user = User(
            id="123",
            name="Rizos",
            email="rizos@test.com",
            type_licence="B",
            licence_expiry_date="31/12/2026"
        )
        
        assert user.id == "123"
        assert user.name == "Rizos"
        assert user.email == "rizos@test.com"
        assert user.type_licence == "B"
        assert user.licence_expiry_date == "31/12/2026"
    
    def test_licencia_se_convierte_a_mayusculas(self):
        """La licencia siempre se guarda en mayúsculas."""
        user = User(
            id="123",
            name="Rizos",
            email="rizos@test.com",
            type_licence="b",  # minúscula
            licence_expiry_date="31/12/2026"
        )
        
        assert user.type_licence == "B"  # Convertida a mayúscula


class TestUserToDict:
    """Tests para el método to_dict()."""
    
    def test_to_dict_devuelve_diccionario(self):
        """to_dict() devuelve un diccionario con todos los campos."""
        user = User(
            id="123",
            name="Rizos",
            email="rizos@test.com",
            type_licence="B",
            licence_expiry_date="31/12/2026"
        )
        
        resultado = user.to_dict()
        
        assert isinstance(resultado, dict)
        assert resultado["id"] == "123"
        assert resultado["name"] == "Rizos"
        assert resultado["email"] == "rizos@test.com"
        assert resultado["type_licence"] == "B"
        assert resultado["licence_expiry_date"] == "31/12/2026"


class TestUserFromDict:
    """Tests para el método from_dict()."""
    
    def test_from_dict_crea_usuario(self):
        """from_dict() crea un User desde un diccionario."""
        data = {
            "id": "123",
            "name": "Rizos",
            "email": "rizos@test.com",
            "type_licence": "B",
            "licence_expiry_date": "31/12/2026"
        }
        
        user = User.from_dict(data)
        
        assert user.id == "123"
        assert user.name == "Rizos"
        assert user.email == "rizos@test.com"


class TestUserCanDrive:
    """Tests para el método can_drive()."""
    
    def test_licencia_B_puede_conducir_coche(self):
        """Usuario con licencia B puede conducir coche."""
        user = User("123", "Rizos", "r@t.com", "B", "31/12/2026")
        assert user.can_drive("coche") == True
    
    def test_licencia_B_no_puede_conducir_moto(self):
        """Usuario con licencia B NO puede conducir moto."""
        user = User("123", "Rizos", "r@t.com", "B", "31/12/2026")
        assert user.can_drive("moto") == False
    
    def test_licencia_A_puede_conducir_moto(self):
        """Usuario con licencia A puede conducir moto."""
        user = User("123", "Rizos", "r@t.com", "A", "31/12/2026")
        assert user.can_drive("moto") == True
    
    def test_licencia_C_puede_conducir_camion(self):
        """Usuario con licencia C puede conducir camión."""
        user = User("123", "Rizos", "r@t.com", "C", "31/12/2026")
        assert user.can_drive("camion") == True
    
    def test_vehiculo_desconocido(self):
        """Vehículo desconocido devuelve False."""
        user = User("123", "Rizos", "r@t.com", "B", "31/12/2026")
        assert user.can_drive("avion") == False
    
    def test_vehiculo_mayusculas(self):
        """Funciona con mayúsculas (se convierte)."""
        user = User("123", "Rizos", "r@t.com", "B", "31/12/2026")
        assert user.can_drive("COCHE") == True


class TestUserIsLicenceExpired:
    """Tests para el método is_licence_expired()."""
    
    def test_licencia_vigente(self):
        """Licencia con fecha futura NO está caducada."""
        fecha_futura = (datetime.now() + timedelta(days=365)).strftime("%d/%m/%Y")
        user = User("123", "Rizos", "r@t.com", "B", fecha_futura)
        
        assert user.is_licence_expired() == False
    
    def test_licencia_caducada(self):
        """Licencia con fecha pasada SÍ está caducada."""
        user = User("123", "Rizos", "r@t.com", "B", "01/01/2020")
        
        assert user.is_licence_expired() == True
    
    def test_fecha_invalida_se_considera_caducada(self):
        """Fecha con formato inválido se considera caducada."""
        user = User("123", "Rizos", "r@t.com", "B", "fecha-invalida")
        
        assert user.is_licence_expired() == True



# ============================================================
# TESTS PARA LA CLASE VEHICLE
# ============================================================

class TestVehicleInit:
    """Tests para la creación de vehículos."""
    
    def test_crear_vehiculo_basico(self):
        """Vehículo se crea con todos los atributos."""
        vehicle = Vehicle(
            id="456",
            brand="Toyota",
            model="Corolla",
            enrolment="1234 BCD",
            type_vehicle="coche",
            owner_id="usuario-1"
        )
        
        assert vehicle.id == "456"
        assert vehicle.brand == "Toyota"
        assert vehicle.model == "Corolla"
        assert vehicle.enrolment == "1234 BCD"
        assert vehicle.type_vehicle == "coche"
        assert vehicle.owner_id == "usuario-1"
    
    def test_matricula_se_convierte_a_mayusculas(self):
        """La matrícula siempre se guarda en mayúsculas."""
        vehicle = Vehicle("456", "Toyota", "Corolla", "1234 bcd", "coche", "usuario-1")
        
        assert vehicle.enrolment == "1234 BCD"
    
    def test_tipo_vehiculo_se_convierte_a_minusculas(self):
        """El tipo de vehículo siempre se guarda en minúsculas."""
        vehicle = Vehicle("456", "Toyota", "Corolla", "1234 BCD", "COCHE", "usuario-1")
        
        assert vehicle.type_vehicle == "coche"


class TestVehicleToDict:
    """Tests para el método to_dict()."""
    
    def test_to_dict_devuelve_diccionario(self):
        """to_dict() devuelve un diccionario con todos los campos."""
        vehicle = Vehicle("456", "Toyota", "Corolla", "1234 BCD", "coche", "usuario-1")
        
        resultado = vehicle.to_dict()
        
        assert isinstance(resultado, dict)
        assert resultado["id"] == "456"
        assert resultado["brand"] == "Toyota"
        assert resultado["model"] == "Corolla"
        assert resultado["enrolment"] == "1234 BCD"
        assert resultado["type_vehicle"] == "coche"
        assert resultado["owner_id"] == "usuario-1"


class TestVehicleFromDict:
    """Tests para el método from_dict()."""
    
    def test_from_dict_crea_vehiculo(self):
        """from_dict() crea un Vehicle desde un diccionario."""
        data = {
            "id": "456",
            "brand": "Toyota",
            "model": "Corolla",
            "enrolment": "1234 BCD",
            "type_vehicle": "coche",
            "owner_id": "usuario-1"
        }
        
        vehicle = Vehicle.from_dict(data)
        
        assert vehicle.id == "456"
        assert vehicle.brand == "Toyota"


class TestVehicleGetRequiredLicence:
    """Tests para el método get_required_licence()."""
    
    def test_coche_requiere_licencia_B(self):
        """Coche requiere licencia B."""
        vehicle = Vehicle("456", "Toyota", "Corolla", "1234 BCD", "coche", "usuario-1")
        
        assert vehicle.get_required_licence() == "B"
    
    def test_moto_requiere_licencia_A(self):
        """Moto requiere licencia A."""
        vehicle = Vehicle("456", "Honda", "CBR", "1234 BCD", "moto", "usuario-1")
        
        assert vehicle.get_required_licence() == "A"
    
    def test_camion_requiere_licencia_C(self):
        """Camión requiere licencia C."""
        vehicle = Vehicle("456", "Volvo", "FH", "1234 BCD", "camion", "usuario-1")
        
        assert vehicle.get_required_licence() == "C"
    
    def test_vehiculo_desconocido_devuelve_none(self):
        """Vehículo desconocido devuelve None."""
        vehicle = Vehicle("456", "Boeing", "747", "1234 BCD", "avion", "usuario-1")
        
        assert vehicle.get_required_licence() == None


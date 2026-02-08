# ============================================================
# TESTS UNITARIOS PARA VALIDACIONES
# Cada test prueba UNA función de forma aislada
# ============================================================

import pytest
from datetime import datetime, timedelta

from app.validators.validations import (
    validate_length,
    only_letters,
    validate_name,
    validate_brand_name,
    validate_email,
    validate_type_driving_licence,
    validate_type_vehicle,
    validate_date_of_driving_license,
    validate_enrolment,
    validate_owner_id_format
)


# ============================================================
# TESTS PARA validate_length()
# ============================================================

class TestValidateLength:
    """Tests para la función validate_length()"""
    
    def test_longitud_correcta(self):
        """Texto dentro del rango es válido."""
        assert validate_length("Rizos", 3, 25) == True
    
    def test_longitud_minima_exacta(self):
        """Texto con longitud mínima exacta es válido."""
        assert validate_length("ABC", 3, 25) == True
    
    def test_longitud_maxima_exacta(self):
        """Texto con longitud máxima exacta es válido."""
        assert validate_length("A" * 25, 3, 25) == True
    
    def test_muy_corto(self):
        """Texto menor al mínimo es inválido."""
        assert validate_length("AB", 3, 25) == False
    
    def test_muy_largo(self):
        """Texto mayor al máximo es inválido."""
        assert validate_length("A" * 30, 3, 25) == False
    
    def test_con_espacios_al_inicio(self):
        """Espacios al inicio se eliminan antes de validar."""
        assert validate_length("   Rizos", 3, 25) == True


# ============================================================
# TESTS PARA only_letters()
# ============================================================

class TestOnlyLetters:
    """Tests para la función only_letters()"""
    
    def test_solo_letras(self):
        """Texto con solo letras es válido."""
        assert only_letters("Rizos") == True
    
    def test_letras_con_espacios(self):
        """Letras con espacios es válido (espacios se ignoran)."""
        assert only_letters("Juan Carlos") == True
    
    def test_con_numeros(self):
        """Texto con números es inválido."""
        assert only_letters("Rizos123") == False
    
    def test_con_caracteres_especiales(self):
        """Texto con caracteres especiales es inválido."""
        assert only_letters("Rizos@#$") == False
    
    def test_con_tildes(self):
        """Texto con tildes es válido."""
        assert only_letters("María") == True


# ============================================================
# TESTS PARA validate_name()
# ============================================================

class TestValidateName:
    """Tests para la función validate_name()"""
    
    def test_nombre_valido(self):
        """Nombre correcto es válido."""
        assert validate_name("Rizos") == True
    
    def test_nombre_con_espacios(self):
        """Nombre con espacios es válido."""
        assert validate_name("Ana María") == True
    
    def test_nombre_muy_corto(self):
        """Nombre de 2 caracteres es inválido."""
        assert validate_name("AB") == False
    
    def test_nombre_con_numeros(self):
        """Nombre con números es inválido."""
        assert validate_name("Rizos123") == False
    
    def test_nombre_vacio(self):
        """Nombre vacío es inválido."""
        assert validate_name("") == False
    
    def test_nombre_solo_espacios(self):
        """Nombre con solo espacios es inválido."""
        assert validate_name("   ") == False


# ============================================================
# TESTS PARA validate_brand_name()
# ============================================================

class TestValidateBrandName:
    """Tests para la función validate_brand_name()"""
    
    def test_marca_valida(self):
        """Marca correcta es válida."""
        assert validate_brand_name("Toyota") == True
    
    def test_marca_con_numeros(self):
        """Marca con números es válida (a diferencia de nombre)."""
        assert validate_brand_name("Peugeot308") == True
    
    def test_marca_muy_corta(self):
        """Marca de 2 caracteres es inválida."""
        assert validate_brand_name("AB") == False


# ============================================================
# TESTS PARA validate_email()
# ============================================================

class TestValidateEmail:
    """Tests para la función validate_email()"""
    
    def test_email_valido_simple(self):
        """Email básico es válido."""
        assert validate_email("rizos@test.com") == True
    
    def test_email_con_puntos(self):
        """Email con puntos en usuario es válido."""
        assert validate_email("rizos.test@gmail.com") == True
    
    def test_email_con_numeros(self):
        """Email con números es válido."""
        assert validate_email("rizos123@test.com") == True
    
    def test_email_sin_arroba(self):
        """Email sin @ es inválido."""
        assert validate_email("rizostest.com") == False
    
    def test_email_sin_dominio(self):
        """Email sin dominio es inválido."""
        assert validate_email("rizos@") == False
    
    def test_email_sin_extension(self):
        """Email sin extensión (.com) es inválido."""
        assert validate_email("rizos@test") == False
    
    def test_email_vacio(self):
        """Email vacío es inválido."""
        assert validate_email("") == False
    
    def test_email_con_espacios(self):
        """Email con espacios es inválido."""
        assert validate_email("rizos @test.com") == False


# ============================================================
# TESTS PARA validate_type_driving_licence()
# ============================================================

class TestValidateTypeDrivingLicence:
    """Tests para la función validate_type_driving_licence()"""
    
    def test_licencia_A(self):
        """Licencia A es válida."""
        assert validate_type_driving_licence("A") == True
    
    def test_licencia_B(self):
        """Licencia B es válida."""
        assert validate_type_driving_licence("B") == True
    
    def test_licencia_C(self):
        """Licencia C es válida."""
        assert validate_type_driving_licence("C") == True
    
    def test_licencia_minuscula(self):
        """Licencia en minúscula es válida (se convierte)."""
        assert validate_type_driving_licence("b") == True
    
    def test_licencia_invalida(self):
        """Licencia D no existe, es inválida."""
        assert validate_type_driving_licence("D") == False
    
    def test_licencia_vacia(self):
        """Licencia vacía es inválida."""
        assert validate_type_driving_licence("") == False


# ============================================================
# TESTS PARA validate_type_vehicle()
# ============================================================

class TestValidateTypeVehicle:
    """Tests para la función validate_type_vehicle()"""
    
    def test_coche(self):
        """Tipo coche es válido."""
        assert validate_type_vehicle("coche") == True
    
    def test_moto(self):
        """Tipo moto es válido."""
        assert validate_type_vehicle("moto") == True
    
    def test_camion(self):
        """Tipo camion es válido."""
        assert validate_type_vehicle("camion") == True
    
    def test_mayusculas(self):
        """Tipo en mayúsculas es válido (se convierte)."""
        assert validate_type_vehicle("COCHE") == True
    
    def test_tipo_invalido(self):
        """Tipo bicicleta no existe, es inválido."""
        assert validate_type_vehicle("bicicleta") == False


# ============================================================
# TESTS PARA validate_date_of_driving_license()
# ============================================================

class TestValidateDateOfDrivingLicense:
    """Tests para la función validate_date_of_driving_license()"""
    
    def test_fecha_futura(self):
        """Fecha futura es válida (licencia vigente)."""
        fecha_futura = (datetime.now() + timedelta(days=365)).strftime("%d/%m/%Y")
        assert validate_date_of_driving_license(fecha_futura) == True
    
    def test_fecha_pasada(self):
        """Fecha pasada es inválida (licencia caducada)."""
        assert validate_date_of_driving_license("01/01/2020") == False
    
    def test_fecha_formato_incorrecto(self):
        """Fecha con formato incorrecto es inválida."""
        assert validate_date_of_driving_license("2025-12-31") == False
    
    def test_fecha_invalida(self):
        """Fecha imposible es inválida."""
        assert validate_date_of_driving_license("32/13/2025") == False
    
    def test_fecha_vacia(self):
        """Fecha vacía es inválida."""
        assert validate_date_of_driving_license("") == False


# ============================================================
# TESTS PARA validate_enrolment()
# ============================================================

class TestValidateEnrolment:
    """Tests para la función validate_enrolment()"""
    
    def test_matricula_actual_con_espacio(self):
        """Matrícula formato actual con espacio es válida."""
        assert validate_enrolment("1234 BCD") == True
    
    def test_matricula_actual_sin_espacio(self):
        """Matrícula formato actual sin espacio es válida."""
        assert validate_enrolment("1234BCD") == True
    
    def test_matricula_antigua(self):
        """Matrícula formato antiguo es válida."""
        assert validate_enrolment("M-1234-AB") == True
    
    def test_matricula_minusculas(self):
        """Matrícula en minúsculas es válida (se convierte)."""
        assert validate_enrolment("1234 cbc") == True
    
    def test_matricula_invalida(self):
        """Matrícula con formato incorrecto es inválida."""
        assert validate_enrolment("ABCD1234") == False
    
    def test_matricula_muy_corta(self):
        """Matrícula muy corta es inválida."""
        assert validate_enrolment("123") == False


# ============================================================
# TESTS PARA validate_owner_id_format()
# ============================================================

class TestValidateOwnerIdFormat:
    """Tests para la función validate_owner_id_format()"""
    
    def test_formato_correcto(self):
        """Formato usuario-1 es válido."""
        assert validate_owner_id_format("usuario-1") == True
    
    def test_formato_numero_grande(self):
        """Formato con número grande es válido."""
        assert validate_owner_id_format("usuario-999") == True
    
    def test_sin_prefijo(self):
        """Sin prefijo 'usuario-' es inválido."""
        assert validate_owner_id_format("1") == False
    
    def test_prefijo_incorrecto(self):
        """Prefijo incorrecto es inválido."""
        assert validate_owner_id_format("user-1") == False
    
    def test_sin_numero(self):
        """Sin número después del prefijo es inválido."""
        assert validate_owner_id_format("usuario-") == False
    
    def test_con_letras_despues(self):
        """Con letras en vez de número es inválido."""
        assert validate_owner_id_format("usuario-abc") == False
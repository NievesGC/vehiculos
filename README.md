# API de Gestión de Usuarios y Vehículos

## Descripción

API REST construida con **FastAPI** para gestionar usuarios con licencias de conducir y sus vehículos. El sistema valida automáticamente la compatibilidad entre tipos de licencias y tipos de vehículos, asegurando que solo usuarios autorizados puedan ser propietarios de ciertos vehículos.

### ¿Qué problema resuelve?

- Gestión centralizada de usuarios y sus licencias de conducir
- Registro y validación de vehículos con propietarios autorizados
- Validación de reglas de negocio complejas (licencia → tipo de vehículo)
- API con manejo de errores completo

---

## Características Principales

- **Crear usuarios** con validación de datos personales y licencias
- **Gestión de vehículos** con validación de propietario
- **Validación de licencias** - Reglas de negocio automáticas
- **Transferencia de propiedad** de vehículos
- **Consulta de vehículos** por propietario
- **Tests automáticos** con cobertura
- **Manejo completo de errores** con respuestas HTTP estándar

---

## Tecnologías Utilizadas


| Categoría               | Tecnología                                           |
| ------------------------ | ----------------------------------------------------- |
| **Backend**              | FastAPI 0.104.1                                       |
| **Servidor**             | Uvicorn 0.24.0 (ASGI)                                 |
| **Validación**          | Pydantic 2.5.0                                        |
| **Validación Email**    | email-validator 2.1.2                                 |
| **Testing**              | Pytest 7.4.3, Pytest-AsyncIO 0.21.1, Pytest-Cov 4.1.0 |
| **Cliente HTTP**         | HTTPX 0.25.1                                          |
| **Lenguaje**             | Python 3.9+                                           |
| **Variables de entorno** | Python-Dotenv 1.0.0                                   |
| **Utilidades**           | Python-DateUtil 2.8.2                                 |

---

## Requisitos Previos

Antes de comenzar, asegúrate de tener instalado:

- **Python** 3.9 o superior. Y más específicamente el proyecto se ha realizado con python==3.9.5


## Instalación de dependencias y verificación
Una vez creado el entorno de trabajo instalar las dependencias desde el archivo requirements

```bash
pip install -r requirements.txt
```

### Verificar instalación

```bash
python -m pytest
```

---

## Cómo Ejecutar

### Desarrollo (con auto-reload)

```bash
uvicorn app.main:app --reload
```

La API estará disponible en: **http://localhost:8000**



### Acceder a la documentación interactiva

- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)

### Main test

He creado un archivo main_test.py que encontrarás en la carpeta root del proyecto donde se realizan algunas interacciones con la api, en caso de querer probarlo mediante script.

---

## Estructura del Proyecto

```
back-end-test/
│
├── app/                          # Código fuente principal
│   ├── __init__.py
│   ├── main.py                   # Configuración de FastAPI
│   ├── exceptions.py             # Excepciones personalizadas
│   │
│   ├── api/                      # Capa de API (rutas y esquemas)
│   │   ├── __init__.py
│   │   ├── routes.py             # Definición de endpoints
│   │   └── schemas.py            # Modelos Pydantic de entrada/salida
│   │
│   ├── domain/                   # Modelos de dominio (entidades)
│   │   ├── __init__.py
│   │   └── models.py             # Clases User y Vehicle
│   │
│   ├── services/                 # Capa de servicios (lógica de negocio)
│   │   ├── __init__.py
│   │   ├── user_service.py       # Lógica de usuarios
│   │   └── vehicle_service.py    # Lógica de vehículos
│   │
│   ├── repositories/             # Capa de acceso a datos
│   │   ├── __init__.py
│   │   ├── base_repository.py    # Clase base (CRUD genérico)
│   │   ├── user_repository.py    # Acceso a usuarios
│   │   └── vehicle_repository.py # Acceso a vehículos
│   │
│   └── validators/               # Validaciones personalizadas
│       ├── __init__.py
│       └── validations.py        # Funciones de validación
│
├── data/                         # Archivos de datos (JSON)
│   ├── users.json
│   └── vehicles.json
│
├── tests/                        # Tests unitarios e integración
│   ├── __init__.py
│   ├── test_models.py            # Tests de modelos
│   ├── test_routes.py            # Tests de endpoints
│   ├── test_services.py          # Tests de servicios
│   └── test_validations.py       # Tests de validaciones
│
├── pytest.ini                    # Configuración de pytest
├── main_test.py                  # Script de ejemplo para interactuar con la API
├── requirements.txt              # Dependencias del proyecto
├── LICENSE                       # Licencia CC0
├── ENFOQUE.md        # Información extra acerca de algunas decisiones técnicas tomadas 
├── README.md                     # Instrucciones de la prueba técnica 
└── README_NEW.md                 # Este archivo
```

### Arquitectura por capas:

```
┌─────────────────────────────────────────┐
│         API (routes.py)                 │  ← HTTP Requests/Responses
├─────────────────────────────────────────┤
│      SERVICES (lógica de negocio)       │  ← Reglas de negocio
├─────────────────────────────────────────┤
│    REPOSITORIES (acceso a datos)        │  ← CRUD operations
├─────────────────────────────────────────┤
│      DOMAIN (modelos/entidades)         │  ← Estructura de datos
└─────────────────────────────────────────┘
```

---

## API Endpoints

### Base URL

```
http://localhost:8000/api/v1
```

### Usuarios

#### Crear usuario

```http
POST /api/v1/users
Content-Type: application/json

{
  "name": "Juan García",
  "email": "juan@example.com",
  "type_licence": "B",
  "licence_expiry_date": "2026-12-31"
}
```

**Respuesta (201 Created):**

```json
{
  "id": "usr_123abc",
  "name": "Juan García",
  "email": "juan@example.com",
  "type_licence": "B",
  "licence_expiry_date": "2026-12-31",
  "user_key": "key_abc123def"
}
```

#### Obtener usuario por clave

```http
GET /api/v1/users/{user_key}
```

#### Obtener todos los usuarios

```http
GET /api/v1/users
```

---

### Vehículos

#### Crear vehículo

```http
POST /api/v1/vehicles
Content-Type: application/json

{
  "brand": "Toyota",
  "model": "Corolla",
  "enrolment": "BDC1234",
  "type_vehicle": "Coche",
  "owner_id": "usr_123abc"
}
```

**Respuesta (201 Created):**

```json
{
  "id": "veh_456def",
  "brand": "Toyota",
  "model": "Corolla",
  "enrolment": "BDC1234",
  "type_vehicle": "Coche",
  "owner_id": "usuario-4"
}
```

#### Obtener vehículos de un propietario

```http
GET /api/v1/users/{owner_id}/vehicles
```

#### Transferir propiedad de vehículo

```http
PUT /api/v1/vehicles/{vehicle_id}/{new_owner_id}
```

**Respuesta (200 OK):**

```json
{
  "new_owner_id": "usuario_4"
}
```

#### Obtener todos los vehículos

```http
GET /api/v1/vehicles
```

---

## Reglas de Negocio

### Tipos de Licencias y Vehículos Permitidos


| Tipo de Licencia | Vehículos Permitidos | Descripción             |
| ---------------- | --------------------- | ------------------------ |
| **A**            | Moto                  | Vehículos de dos ruedas |
| **B**            | Coche                 | Vehículos particulares  |
| **C**            | Camión               | Vehículos de carga      |

### Validaciones Implementadas

- Las **licencias deben ser válidas** (A, B o C)
- Las licencias **no pueden estar caducadas**
- Las **matrículas deben ser únicas** en el sistema
- El **propietario debe tener licencia válida** para el tipo de vehículo
- El **propietario debe existir** en el sistema
- Los **datos deben ser válidos** (email, formato del usuario, fecha, entre otras)

---

## Configuración

### Archivo pytest.ini

```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
```
---

## Testing

### Ejecutar todos los tests

```bash
pytest
```
## Manejo de Errores

La API implementa códigos HTTP estándar:


| Código | Descripción                | Ejemplo                        |
| ------- | --------------------------- | ------------------------------ |
| **201** | Recurso creado exitosamente | Usuario/Vehículo creado       |
| **400** | Solicitud inválida         | Datos incompletos o inválidos |
| **404** | Recurso no encontrado       | Usuario o vehículo no existe  |
| **409** | Conflicto                   | Matrícula duplicada           |
| **500** | Error interno del servidor  | Error inesperado               |

### Ejemplo de respuesta de error:

```json
{
  "detail": "La matrícula 1234BFC ya existe en el sistema"
}
```
## Autores

- **Nieves Gómez Carrasco** - [GitHub](https://github.com/NievesGC)

## Contacto

- **Email:** gomezcarrasconieves@gmail.com

---

## Historial de Cambios

### v1.0.0 (2025-11-29)

- ✅ Lanzamiento inicial
- ✅ Endpoints de usuarios (POST, GET) completamente funcionales
- ✅ Endpoints de vehículos (POST, PUT, GET) con validaciones
- ✅ Principales validaciones de reglas de negocio
- ✅ Sistema de excepciones personalizadas implementado
- ✅ Middleware CORS habilitado para acceso desde otros dominios
- ✅ Health check endpoints (/health y /)
- ✅ Documentación automática Swagger
- ✅ Tests unitarios y de integración
- ✅ Validaciones de licencias y tipos de vehículos
- ✅ Manejo completo de errores HTTP
- ✅ Separación por capas (API, Services, Repositories, Domain)

---

**Última actualización:** 29 de Noviembre, 2025

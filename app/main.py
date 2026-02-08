from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router



# Crear la aplicación FastAPI
app = FastAPI(
    title="API de Gestión de Usuarios y Vehículos",
    description="""
    API REST para gestionar usuarios con licencias de conducir y sus vehículos.
    
    ## Funcionalidades
    
    ### Usuarios
    * Crear usuarios con validación de datos
    * Consultar usuarios por clave o ID
    * Validar licencias de conducir
    
    ### Vehículos
    * Crear vehículos con validación de propietario y licencia
    * Consultar vehículos
    * Validar que matrícula sea única
    * Verificar que propietario tenga licencia correcta
    
    ## Reglas de Negocio
    
    * Licencia A → Motos
    * Licencia B → Coches
    * Licencia C → Camiones
    * Las licencias deben estar vigentes (no caducadas)
    * Las matrículas deben ser únicas
    """,
    version="1.0.0",
    contact={
        "name": "Equipo de Desarrollo",
        "email": "dev@example.com"
    },
    license_info={
        "name": "MIT"
    }
)


# Configurar CORS (permitir peticiones desde otros dominios)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especificar dominios concretos
    allow_credentials=True,
    allow_methods=["*"],  # Permite GET, POST, PUT, DELETE, etc.
    allow_headers=["*"],
)


# Registrar las rutas de la API
app.include_router(
    router,
    prefix="/api/v1",  # Todas las rutas empezarán con /api/v1
    tags=["API"]
)


# Endpoint raíz (health check)
@app.get("/", tags=["Health"])
def root():
    """
    Endpoint raíz - Health check
    
    Verifica que la API está funcionando correctamente
    """
    return {
        "status": "online",
        "message": "API de Gestión de Usuarios y Vehículos",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }


# Endpoint de información de la API
@app.get("/health", tags=["Health"])
def health_check():
    """
    Health check endpoint
    
    Retorna el estado de salud de la API
    """
    return {
        "status": "healthy",
        "service": "Users and Vehicles API",
        "version": "1.0.0"
    }


# Punto de entrada cuando se ejecuta directamente
if __name__ == "__main__":
    import uvicorn
    
    # Ejecutar el servidor
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",  # Escucha en todas las interfaces
        port=8000,       # Puerto 8000
        reload=True      # Auto-reload cuando cambia el código (solo desarrollo)
    )


import requests
from datetime import datetime, timedelta
from typing import Dict


# Configuración de la API
BASE_URL = "http://127.0.0.1:8000"
API_URL = f"{BASE_URL}/api/v1"



def create_user_with_licence(
    name: str, 
    email: str, 
    licence_type: str, 
    valid_until: str
) -> Dict:
    user_data = {
        "name": name,
        "email": email,
        "type_licence": licence_type,
        "licence_expiry_date": valid_until
    }

    response = requests.post(f"{API_URL}/users", json=user_data)
    print(response)
    
    if response.ok:
        return response.json()
    return {}


def create_vehicle(
    brand: str,
    model: str,
    enrolment: str,
    type_vehicle: str,
    owner_id: str
) -> Dict:
    vehicle_data = {
        "brand": brand,
        "model": model,
        "enrolment": enrolment,
        "type_vehicle": type_vehicle,
        "owner_id": owner_id
    }
    
    response = requests.post(f"{API_URL}/vehicles", json=vehicle_data)
    
    if response.ok:
        return response.json()
    return {}


def transfer_vehicle_ownership(vehicle_id: str, new_owner_id: str) -> bool:
    new_owner = {
        "new_owner_id": new_owner_id
    }
    response = requests.put(f"{API_URL}/vehicles/{vehicle_id}/owner", json=new_owner)
    if response.ok:
        return True
    return False




def main():
    print("Prueba en script de la API")
    
    # Fechas de expiración
    future_date = (datetime.now() + timedelta(days=365)).strftime("%d/%m/%Y")
    
    # Crear usuario con licencia B 
    print("Creando usuario...")
    user_1 = create_user_with_licence(
        name="Jose Antonio",
        email="jose.123@yahoo.es",
        licence_type="B",
        valid_until=future_date
    )
    
    user_1_id=user_1.get("user_key")
    print(f"Usuario: {user_1_id} creado")
    
    # Crear vehículo 
    print("Creando coche para este usuario...")
    vehicle_1 = create_vehicle(
        brand="Toyota",
        model="Corolla",
        enrolment="1235 LKS",
        type_vehicle="coche",
        owner_id=user_1_id
    )
    

    vehicle_1_id=vehicle_1.get('id')
    
    print(f"ID del vehículo creado:{vehicle_1_id}")
    
    # Crear usuario 2 
    print("Creando otro uusuario con licencia B...")
    user_2 = create_user_with_licence(
        name="María Nini",
        email="maria@hotmail.com",
        licence_type="B",
        valid_until=future_date
    )
    user_2_id=user_2.get("user_key")
    print(f"Usuario: {user_2_id} creado")
    
   
    transfer_result=transfer_vehicle_ownership(vehicle_1_id, user_2_id)
    if transfer_result:
        print(f"Vehiculo {vehicle_1_id} transferido a {user_2_id}")

    


if __name__ == "__main__":
    main()

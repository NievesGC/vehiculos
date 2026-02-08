import json
import os
from typing import Optional, List
from app.domain.models import Vehicle
from app.repositories.base_repository import  load_json, save_json

# REPOSITORIO DE VEHÍCULOS
# Capa de acceso a datos para vehículos
# Leer y escribir vehículos en JSON

VEHICLES_FILE = "data/vehicles.json"


def load_vehicles():
    if not os.path.exists(VEHICLES_FILE):
        return load_json(VEHICLES_FILE, [])
    
    # Leer el archivo JSON
    with open(VEHICLES_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)
        return data


def save_vehicles(vehicles):
    save_json(VEHICLES_FILE, vehicles)


def get_vehicle_by_id(vehicle_id):
    vehicles_data = load_vehicles()
    
    for vehicle_dict in vehicles_data:
        if vehicle_dict["id"] == vehicle_id:
            return Vehicle.from_dict(vehicle_dict)
    
    return None


def get_all_vehicles():
    return load_vehicles()


def get_vehicles_by_owner(owner_id):
    vehicles_data = load_vehicles()
    
    owner_vehicles = []
    for vehicle_dict in vehicles_data:
        if vehicle_dict["owner_id"] == owner_id:
            owner_vehicles.append(Vehicle.from_dict(vehicle_dict))
    
    return owner_vehicles


def create_vehicle(vehicle):
    vehicles_data = load_vehicles()
    vehicles_data.append(vehicle.to_dict())
    save_vehicles(vehicles_data)
    return vehicle.id


def update_vehicle(vehicle_id, vehicle):
    vehicles_data = load_vehicles()

    for i, vehicle_dict in enumerate(vehicles_data):
        if vehicle_dict["id"] == vehicle_id:
            vehicles_data[i] = vehicle.to_dict()
            save_vehicles(vehicles_data)
            return True
    
    return False


def delete_vehicle(vehicle_id):
    vehicles_data = load_vehicles()
    
    for i, vehicle_dict in enumerate(vehicles_data):
        if vehicle_dict["id"] == vehicle_id:
            vehicles_data.pop(i)
            save_vehicles(vehicles_data)
            return True
    
    return False


def enrolment_exists(enrolment):
    vehicles_data = load_vehicles()
    
    for vehicle_dict in vehicles_data:
        if vehicle_dict["enrolment"].upper() == enrolment.upper():
            return True
    return False

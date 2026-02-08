import json
import os
import uuid


# REPOSITORIO BASE

# Evita duplicar código de lectura/escritura de JSON


def generate_uuid():
    new_uuid = uuid.uuid4()
    return str(new_uuid)

def load_json(file_path, default_value):
    # Si el archivo no existe, devolver el valor por defecto [] o {}.
    if not os.path.exists(file_path):
        return default_value
    
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)
        return data

def save_json(file_path, data):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)
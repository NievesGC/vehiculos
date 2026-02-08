import json
import os
import uuid
from typing import Optional, Dict
from app.domain.models import User
from app.repositories.base_repository import generate_uuid, load_json, save_json

# REPOSITORIO DE USUARIOS

USERS_FILE = "data/users.json"



def load_users():
    return load_json(USERS_FILE, {})


def save_users(users):
    save_json(USERS_FILE, users)


def get_user_by_key(user_key):
    users_data = load_users()
    
    if user_key in users_data.keys():
        return User.from_dict(users_data[user_key])
    
    return None


def get_user_by_id(user_id):
    users_data = load_users()
    
    for user_dict in users_data.values():
        if user_dict["id"] == user_id:
            return User.from_dict(user_dict)
    
    return None

def get_all_users():
    return load_users()


def create_user_owner(user):
    users_data = load_users()
    
    if users_data:
        existing_numbers = []
        for key in users_data.keys():
            number = int(key.split("-")[1])
            existing_numbers.append(number)
        next_number = max(existing_numbers) + 1
    else:
        next_number = 1
    
    user_key = f"usuario-{next_number}"
    users_data[user_key] = user.to_dict()
    save_users(users_data)
    return user_key


def update_user(user_key, user):
    users_data = load_users()
    
    if user_key not in users_data:
        return False
    
    # Actualizar el usuario
    users_data[user_key] = user.to_dict()
    save_users(users_data)
    return True

def delete_user(user_key):
    users_data = load_users()
    
    if user_key not in users_data:
        return False
    
    del users_data[user_key]
    save_users(users_data)
    return True


def user_key_exists(user_key):
    users_data = load_users()
    return user_key in users_data
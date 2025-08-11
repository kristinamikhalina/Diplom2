from data import BASE_URL, USER_REGISTER_URL, USER_UPDATE_URL
import pytest
import random
import requests
import string

@pytest.fixture()
def create_and_delete_user():
    def generate_random_string(length):
        return ''.join(random.choice(string.ascii_lowercase) for i in range(length))

    email = generate_random_string(10) + "@mail.ru"
    password = generate_random_string(10)
    name = generate_random_string(10)

    user_data = {
        "name": name,
        "email": email,
        "password": password
    }
    response = requests.post(f'{BASE_URL}{USER_REGISTER_URL}', json=user_data)
    access_token = response.json().get("accessToken")
    refresh_token = response.json().get("refreshToken")

    yield {
        'success': True,
        'status_code': response.status_code,
        'name': name,
        'email': email,
        'password': password,
        'access_token': access_token,
        'refresh_token': refresh_token
    }

    if access_token:
        headers = {
            'Authorization': access_token
        }
    delete_response = requests.delete(f'{BASE_URL}{USER_UPDATE_URL}', headers=headers)
    delete_response.raise_for_status() # Проверка успешного удаления


#фикстура для создания юзера без обязательных полей
@pytest.fixture()
def create_user_without_obligatory_field(params):
    response = requests.post(f'{BASE_URL}{USER_REGISTER_URL}', json=params)
    access_token = response.json().get("accessToken")

    yield {
        'success': False,
        'status_code': response.status_code,
        'response_json': response.json(),
        'access_token': access_token
    }
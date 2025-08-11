import  allure
import pytest


from data import USER_NO_EMAIL, USER_NO_NAME, USER_NO_PASSWORD
from methods.user_methods import UserMethods

class TestUser:

    @allure.title("Успешное создание пользователя с уникальными данными")
    def test_create_user_successful(self, create_and_delete_user):
        user = create_and_delete_user
        assert user['status_code'] == 200 and user['success'] == True

    @allure.title("Ошибка при создании двух одинаковых пользователей")
    def test_create_duplicate_user(self, create_and_delete_user):
        user = create_and_delete_user
        second_user = {
            "name": user['name'],
            "email": user['email'],
            "password": user['password']
        }
        user = UserMethods()
        response, status_code = user.create_user_successful(second_user)
        message = "User already exists"
        assert status_code == 403 and response["message"] == message


    @allure.title("Ошибка при создании пользователя без передачи обязательного поля")
    @pytest.mark.parametrize(
        'params',
        [
            USER_NO_EMAIL,
            USER_NO_NAME,
            USER_NO_PASSWORD
        ]
    )
    def test_create_user_without_some_obligatory_field(self, create_user_without_obligatory_field, params):
        user = create_user_without_obligatory_field
        message = "Email, password and name are required fields"
        assert user['status_code'] == 403 and user['response_json'].get("message") == message


    @allure.title("Логин под существующим пользователем")
    def test_login_user_successful(self, create_and_delete_user):
        user = create_and_delete_user
        user_data = {
            "email": user['email'],
            "password": user['password']
        }
        user = UserMethods()
        response, status_code = user.login_user_successful(user_data)
        assert status_code == 200 and response["success"] == True

    @allure.title("Логин с неверной парой логин-пароль")
    def test_login_user_invalid_credentials(self, create_and_delete_user):
        user = create_and_delete_user
        invalid_user_data = {
            "email": user['email'],
            "password": "wrong_password"
        }
        user = UserMethods()
        response, status_code = user.login_user_successful(invalid_user_data)
        message = "email or password are incorrect"
        assert status_code == 401 and response["message"] == message

    @allure.title("Изменение name пользователя с авторизацией")
    def test_change_user_name_after_authorization(self, create_and_delete_user):
        user = create_and_delete_user
        headers = {
            'Authorization': user['access_token']
        }
        params = {
            "email": user['email'],
            "name": "Kristina"
        }
        user = UserMethods()
        response, status_code, data = user.update_user_successful(headers, params)
        assert status_code == 200 and response["user"]["name"] == "Kristina"

    @allure.title("Изменение email пользователя с авторизацией")
    def test_change_user_email_after_authorization(self, create_and_delete_user):
        user = create_and_delete_user
        headers = {
            'Authorization': user['access_token']
        }
        params = {
            "email": "krsitna6789@mail.ru",
            "name": user['name']
        }
        user = UserMethods()
        response, status_code, data = user.update_user_successful(headers, params)
        assert status_code == 200 and response["user"]["email"] == "krsitna6789@mail.ru"


    @allure.title("Изменение name пользователя без авторизации")
    def test_change_user_name_without_authorization(self, create_and_delete_user):
        user = create_and_delete_user
        headers = None
        params = {
            "email": user['email'],
            "name": "Kristina"
        }
        user = UserMethods()
        response, status_code, data = user.update_user_successful(headers, params)
        message = "You should be authorised"
        assert status_code == 401 and response["message"] == message

    @allure.title("Изменение email пользователя без авторизации")
    def test_change_user_email_without_authorization(self, create_and_delete_user):
        user = create_and_delete_user
        headers = None
        params = {
            "email": user['email'],
            "name": "Kristina"
        }
        user = UserMethods()
        response, status_code, data = user.update_user_successful(headers, params)
        message = "You should be authorised"
        assert status_code == 401 and response["message"] == message






